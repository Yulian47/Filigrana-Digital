/* three-lite: мінімальна заміна THREE для сцени з тетраедрами (інстансинг, WebGL1/2). ~5 КБ замість 600 КБ. */
(function (g) {
  var V3 = function (x, y, z) { this.x = x || 0; this.y = y || 0; this.z = z || 0; };
  V3.prototype.set = function (x, y, z) { this.x = x; this.y = y; this.z = z; return this; };
  V3.prototype.sub = function (v) { this.x -= v.x; this.y -= v.y; this.z -= v.z; return this; };
  V3.prototype.normalize = function () { var l = Math.sqrt(this.x * this.x + this.y * this.y + this.z * this.z) || 1; this.x /= l; this.y /= l; this.z /= l; return this; };
  V3.prototype.setScalar = function (s) { this.x = this.y = this.z = s; return this; };
  V3.prototype.unproject = function (cam) { /* камера без обертання: аналітична обернена проєкція */
    var t = Math.tan(cam.fov * Math.PI / 360), n = cam.near, f = cam.far;
    var A = (f + n) / (n - f), B = 2 * f * n / (n - f), zv = B / (-this.z - A);
    var d = -zv;
    this.x = cam.position.x + this.x * t * cam.aspect * d; this.y = cam.position.y + this.y * t * d; this.z = cam.position.z - d; return this;
  };
  var Col = function (h) { this.r = this.g = this.b = 0; if (h !== undefined) this.setHex(h); };
  Col.prototype.setHex = function (h) { this.r = (h >> 16 & 255) / 255; this.g = (h >> 8 & 255) / 255; this.b = (h & 255) / 255; return this; };
  Col.prototype.lerp = function (c, a) { this.r += (c.r - this.r) * a; this.g += (c.g - this.g) * a; this.b += (c.b - this.b) * a; return this; };
  function euler(te, o, x, y, z, s) { /* порядок XYZ, як у three */
    var a = Math.cos(x), b = Math.sin(x), c = Math.cos(y), d = Math.sin(y), e = Math.cos(z), f = Math.sin(z), ae = a * e, af = a * f, be = b * e, bf = b * f;
    te[o] = c * e * s; te[o + 1] = (af + be * d) * s; te[o + 2] = (bf - ae * d) * s; te[o + 3] = 0;
    te[o + 4] = -c * f * s; te[o + 5] = (ae - bf * d) * s; te[o + 6] = (be + af * d) * s; te[o + 7] = 0;
    te[o + 8] = d * s; te[o + 9] = -b * c * s; te[o + 10] = a * c * s; te[o + 11] = 0;
  }
  var Obj = function () { this.position = new V3(); this.rotation = { x: 0, y: 0, z: 0, set: function (x, y, z) { this.x = x; this.y = y; this.z = z; } }; this.scale = new V3(1, 1, 1); this.matrix = { elements: new Float32Array(16) }; this.children = []; };
  Obj.prototype.add = function (o) { this.children.push(o); return this; };
  Obj.prototype.updateMatrix = function () {
    var te = this.matrix.elements, p = this.position, r = this.rotation; euler(te, 0, r.x, r.y, r.z, this.scale.x);
    te[12] = p.x; te[13] = p.y; te[14] = p.z; te[15] = 1;
  };
  var Light = function (color, intensity) { Obj.call(this); this.color = new Col(color); this.intensity = intensity; };
  Light.prototype = Object.create(Obj.prototype);
  var Inst = function (geo, mat, n) { Obj.call(this); this.geometry = geo; this.material = mat; this.count = n; this.instanceMatrix = { array: new Float32Array(n * 16), needsUpdate: true }; this.instanceColor = { array: new Float32Array(n * 3).fill(1), needsUpdate: true }; };
  Inst.prototype = Object.create(Obj.prototype);
  Inst.prototype.setMatrixAt = function (i, m) { this.instanceMatrix.array.set(m.elements, i * 16); };
  Inst.prototype.setColorAt = function (i, c) { var a = this.instanceColor.array; a[i * 3] = c.r; a[i * 3 + 1] = c.g; a[i * 3 + 2] = c.b; };
  var Cam = function (fov, aspect, near, far) { Obj.call(this); this.fov = fov; this.aspect = aspect; this.near = near; this.far = far; this.proj = new Float32Array(16); };
  Cam.prototype = Object.create(Obj.prototype);
  Cam.prototype.updateProjectionMatrix = function () {
    var f = 1 / Math.tan(this.fov * Math.PI / 360), n = this.near, fa = this.far, m = this.proj; m.fill(0);
    m[0] = f / this.aspect; m[5] = f; m[10] = (fa + n) / (n - fa); m[11] = -1; m[14] = 2 * fa * n / (n - fa);
  };
  var Clock = function () { this.t0 = 0; };
  Clock.prototype.getElapsedTime = function () { var n = performance.now(); if (!this.t0) this.t0 = n; return (n - this.t0) / 1e3; };
  var s = Math.sqrt(1 / 3);
  function Tetra(r) { /* 4 грані з плоскими нормалями */
    var v = [[1, 1, 1], [-1, -1, 1], [-1, 1, -1], [1, -1, -1]].map(function (a) { return [a[0] * s * r, a[1] * s * r, a[2] * s * r]; }), idx = [2, 1, 0, 0, 3, 2, 1, 3, 0, 2, 3, 1], pos = [], nor = [];
    for (var f = 0; f < 4; f++) {
      var A = v[idx[f * 3]], B = v[idx[f * 3 + 1]], C = v[idx[f * 3 + 2]], e1 = [B[0] - A[0], B[1] - A[1], B[2] - A[2]], e2 = [C[0] - A[0], C[1] - A[1], C[2] - A[2]],
          n = [e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]], l = Math.sqrt(n[0] * n[0] + n[1] * n[1] + n[2] * n[2]);
      [A, B, C].forEach(function (p) { pos.push(p[0], p[1], p[2]); nor.push(n[0] / l, n[1] / l, n[2] / l); });
    }
    return { pos: new Float32Array(pos), nor: new Float32Array(nor) };
  }
  var Mat = function (o) { o = o || {}; this.opacity = o.opacity === undefined ? 1 : o.opacity; };
  var VS = 'attribute vec3 aP;attribute vec3 aN;attribute vec4 m0;attribute vec4 m1;attribute vec4 m2;attribute vec4 m3;attribute vec3 aC;uniform mat4 uG;uniform mat4 uProj;uniform vec3 uCam;varying vec3 vN;varying vec3 vW;varying vec3 vC;void main(){mat4 I=mat4(m0,m1,m2,m3);vec4 w=uG*(I*vec4(aP,1.));vW=w.xyz;vN=mat3(uG)*(mat3(I)*aN);vC=aC;gl_Position=uProj*vec4(w.xyz-uCam,1.);}';
  var FS = '#ifdef GL_FRAGMENT_PRECISION_HIGH\nprecision highp float;\n#else\nprecision mediump float;\n#endif\nvarying vec3 vN;varying vec3 vW;varying vec3 vC;uniform vec3 uCam;uniform vec3 uAmb;uniform vec3 uKd;uniform vec3 uKc;uniform vec3 uRp;uniform vec3 uRc;uniform float uRd;uniform float uOp;void main(){vec3 N=normalize(vN);vec3 V=normalize(uCam-vW);vec3 d=vC*0.82;vec3 sp=mix(vec3(0.04),vC,0.1);vec3 col=uAmb*d;'
    + 'vec3 L=normalize(uKd);float nl=max(dot(N,L),0.);vec3 H=normalize(L+V);col+=uKc*nl*d+uKc*sp*pow(max(dot(N,H),0.),28.)*nl*3.4;'
    + 'vec3 Dp=uRp-vW;float dl=length(Dp);L=Dp/dl;nl=max(dot(N,L),0.);H=normalize(L+V);float at=pow(clamp(1.-dl/uRd,0.,1.),1.);col+=uRc*1.5*at*(nl*d+sp*pow(max(dot(N,H),0.),28.)*nl*3.4);'
    + 'gl_FragColor=vec4(col,uOp);}';
  var SVS = 'attribute vec2 aQ;attribute vec4 m0;attribute vec4 m1;attribute vec4 m2;attribute vec4 m3;uniform mat4 uG;uniform mat4 uProj;uniform vec3 uCam;uniform vec3 uLd;uniform float uPz;uniform float uSz;varying vec2 vQ;void main(){vec4 w=uG*vec4(m3.xyz,1.);float t=(uPz-w.z)/uLd.z;vec3 p=w.xyz+uLd*t;p.xy+=aQ*uSz*(1.+abs(t)*.12);p.z=uPz;vQ=aQ;gl_Position=uProj*vec4(p-uCam,1.);}';
  var SFS = 'precision mediump float;varying vec2 vQ;uniform vec4 uCol;void main(){float r=dot(vQ,vQ);if(r>1.)discard;gl_FragColor=vec4(uCol.rgb,uCol.a*exp(-r*3.));}';
  var Rend = function (o) {
    var c = this.canvas = o.canvas, gl = this.gl = c.getContext('webgl2', { antialias: true, alpha: true }) || c.getContext('webgl', { antialias: true, alpha: true });
    if (!gl) throw 0;
    var ext = gl.drawArraysInstanced ? null : gl.getExtension('ANGLE_instanced_arrays'); if (!gl.drawArraysInstanced && !ext) throw 0;
    this.div = function (l, d) { gl.drawArraysInstanced ? gl.vertexAttribDivisor(l, d) : ext.vertexAttribDivisorANGLE(l, d); };
    this.draw = function (n, k) { gl.drawArraysInstanced ? gl.drawArraysInstanced(gl.TRIANGLES, 0, n, k) : ext.drawArraysInstancedANGLE(gl.TRIANGLES, 0, n, k); };
    function sh(t, src) { var s2 = gl.createShader(t); gl.shaderSource(s2, src); gl.compileShader(s2); if (!gl.getShaderParameter(s2, gl.COMPILE_STATUS)) throw 0; return s2; }
    var pr = this.pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); ['aP', 'aN', 'm0', 'm1', 'm2', 'm3', 'aC'].forEach(function (n, i) { gl.bindAttribLocation(pr, i, n); }); gl.linkProgram(pr); if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw 0;
    gl.useProgram(pr); this.loc = {}; var self = this;
    ['aP', 'aN', 'm0', 'm1', 'm2', 'm3', 'aC'].forEach(function (n) { self.loc[n] = gl.getAttribLocation(pr, n); });
    ['uG', 'uProj', 'uCam', 'uAmb', 'uKd', 'uKc', 'uRp', 'uRc', 'uRd', 'uOp'].forEach(function (n) { self.loc[n] = gl.getUniformLocation(pr, n); });
    /* ── тінь: м'які плями, спроєктовані вздовж світла на площину за фігурою ── */
    var sp = this.sp = gl.createProgram(); gl.attachShader(sp, sh(gl.VERTEX_SHADER, SVS)); gl.attachShader(sp, sh(gl.FRAGMENT_SHADER, SFS));
    gl.bindAttribLocation(sp, 0, 'aQ'); ['m0', 'm1', 'm2', 'm3'].forEach(function (n, i) { gl.bindAttribLocation(sp, 2 + i, n); }); gl.linkProgram(sp);
    this.sloc = {}; if (gl.getProgramParameter(sp, gl.LINK_STATUS)) { ['uG', 'uProj', 'uCam', 'uLd', 'uPz', 'uSz', 'uCol'].forEach(function (n) { self.sloc[n] = gl.getUniformLocation(sp, n); }); this.sok = 1; }
    this.quad = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, this.quad); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, 1, 1, -1, -1, 1, 1, -1, 1]), gl.STATIC_DRAW);
    this.shadow = { on: 1, z: -1.9, size: .3, alpha: .016 };
    this.bufs = null; this.pr0 = 1;
    gl.enable(gl.DEPTH_TEST); gl.enable(gl.BLEND); gl.blendFuncSeparate(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA, gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.clearColor(0, 0, 0, 0);
  };
  Rend.prototype.setPixelRatio = function (r) { this.pr0 = r; };
  Rend.prototype.setSize = function (w, h) { this.canvas.width = Math.round(w * this.pr0); this.canvas.height = Math.round(h * this.pr0); this.gl.viewport(0, 0, this.canvas.width, this.canvas.height); };
  Rend.prototype.render = function (scene, cam) {
    var gl = this.gl, L = this.loc, mesh = null, amb = null, key = null, rim = null, k;
    scene.children.forEach(function (o) { if (o instanceof Inst) mesh = o; else if (o.isAmb) amb = o; else if (o.isDir) key = o; else if (o.isPt) rim = o; else if (o.children) o.children.forEach(function (q) { if (q instanceof Inst) { mesh = q; mesh.parentObj = o; } }); });
    if (!mesh) return;
    var grp = mesh.parentObj || mesh; if (!this.bufs) {
      var t = mesh.geometry, mk = function (data, usage) { var b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, data, usage); return b; };
      this.bufs = { p: mk(t.pos, gl.STATIC_DRAW), n: mk(t.nor, gl.STATIC_DRAW), m: mk(mesh.instanceMatrix.array, gl.DYNAMIC_DRAW), c: mk(mesh.instanceColor.array, gl.DYNAMIC_DRAW), nv: t.pos.length / 3 };
    }
    var a3 = function (loc, buf, size, stride, off, div) { gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, size, gl.FLOAT, false, stride, off); this.div(loc, div); }.bind(this);
    var B2 = this.bufs;
    if (mesh.instanceMatrix.needsUpdate) { gl.bindBuffer(gl.ARRAY_BUFFER, B2.m); gl.bufferSubData(gl.ARRAY_BUFFER, 0, mesh.instanceMatrix.array); mesh.instanceMatrix.needsUpdate = false; }
    if (mesh.instanceColor.needsUpdate) { gl.bindBuffer(gl.ARRAY_BUFFER, B2.c); gl.bufferSubData(gl.ARRAY_BUFFER, 0, mesh.instanceColor.array); mesh.instanceColor.needsUpdate = false; }
    grp.updateMatrix();
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    var sh0 = this.shadow, kd0 = key.position, kl0 = Math.sqrt(kd0.x * kd0.x + kd0.y * kd0.y + kd0.z * kd0.z);
    var shA = document.documentElement.getAttribute('data-theme') === 'light' ? sh0.alpha : 0;
    if (this.sok && sh0 && sh0.on && shA > 0) {
      var SL = this.sloc; gl.useProgram(this.sp); gl.disable(gl.DEPTH_TEST);
      a3(0, this.quad, 2, 0, 0, 0); for (k = 0; k < 4; k++) a3(2 + k, B2.m, 4, 64, k * 16, 1);
      gl.uniformMatrix4fv(SL.uG, false, grp.matrix.elements); gl.uniformMatrix4fv(SL.uProj, false, cam.proj); gl.uniform3f(SL.uCam, cam.position.x, cam.position.y, cam.position.z);
      gl.uniform3f(SL.uLd, -kd0.x / kl0, -kd0.y / kl0, -kd0.z / kl0); gl.uniform1f(SL.uPz, sh0.z); gl.uniform1f(SL.uSz, sh0.size);
      var sc = sh0.color || [.03, .09, .11]; gl.uniform4f(SL.uCol, sc[0], sc[1], sc[2], shA);
      this.draw(6, mesh.count); gl.enable(gl.DEPTH_TEST); gl.useProgram(this.pr);
    }
    a3(L.aP, B2.p, 3, 0, 0, 0); a3(L.aN, B2.n, 3, 0, 0, 0); for (k = 0; k < 4; k++) a3(L['m' + k], B2.m, 4, 64, k * 16, 1); a3(L.aC, B2.c, 3, 0, 0, 1);
    gl.uniformMatrix4fv(L.uG, false, grp.matrix.elements); gl.uniformMatrix4fv(L.uProj, false, cam.proj);
    gl.uniform3f(L.uCam, cam.position.x, cam.position.y, cam.position.z);
    gl.uniform3f(L.uAmb, amb.intensity, amb.intensity, amb.intensity);
    var kd = key.position, kl = Math.sqrt(kd.x * kd.x + kd.y * kd.y + kd.z * kd.z); gl.uniform3f(L.uKd, kd.x / kl, kd.y / kl, kd.z / kl); gl.uniform3f(L.uKc, key.intensity, key.intensity, key.intensity);
    gl.uniform3f(L.uRp, rim.position.x, rim.position.y, rim.position.z); gl.uniform3f(L.uRc, rim.color.r * rim.intensity, rim.color.g * rim.intensity, rim.color.b * rim.intensity); gl.uniform1f(L.uRd, rim.distance || 40);
    gl.uniform1f(L.uOp, mesh.material.opacity);
    this.draw(B2.nv, mesh.count);
  };
  g.THREE = {
    Vector3: V3, Color: Col, Object3D: Obj, Group: Obj, Clock: Clock, Scene: Obj, PerspectiveCamera: Cam, InstancedMesh: Inst, MeshStandardMaterial: Mat, WebGLRenderer: Rend,
    TetrahedronGeometry: Tetra,
    AmbientLight: function (c, i) { var l = new Light(c, i); l.isAmb = 1; return l; },
    DirectionalLight: function (c, i) { var l = new Light(c, i); l.isDir = 1; return l; },
    PointLight: function (c, i, d) { var l = new Light(c, i); l.isPt = 1; l.distance = d; return l; }
  };
})(window);
