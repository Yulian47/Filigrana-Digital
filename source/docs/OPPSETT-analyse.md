# GA4 i GTM (GTM-5XWSK3KG) med Consent Mode, og mål

## Hva nettsiden allerede gjør
- Consent Mode v2: alle samtykker settes til `denied` ved sidelasting; GTM lastes først når besøkende godtar statistikk i cookie-vinduet (da settes `analytics_storage = granted`).
- `brief.html` og `aksept.html` leser samme samtykke (localStorage `fg-consent`) og laster GTM bare hvis det er gitt.
- Hendelser (ingen personopplysninger) sendes til `dataLayer`:
  | Mål | Hendelse | Parametre |
  |---|---|---|
  | Sendt forespørsel | `generate_lead` | `lead_type`, `package`, `language` |
  | Fylt ut brief | `brief_submit` | `package`, `language` |
  | Akseptert | `terms_accept` | `package`, `terms_version`, `language` |

## Det du må gjøre i Google (ikke mulig for meg uten tilgang)
1. **GA4:** Admin → opprett egenskap og web-datastrøm for filigranadigital.no → kopier Measurement ID (`G-…`).
2. **GTM:** Admin → Import container → velg `gtm-container-import.json` → «Merge» → «Rename conflicting tags». (Filen er laget for hånd og ikke testet mot din container: kontroller i forhåndsvisning.)
3. Åpne variabelen **GA4 Measurement ID** og lim inn ditt `G-…`.
4. Tagger har «Consent settings → Require additional consent: analytics_storage». Sjekk i «Consent overview».
5. **Preview** i GTM: åpne siden, godta statistikk, send et testskjema. Du skal se `generate_lead` utløse taggen.
6. **Publish** i GTM.
7. I GA4: Admin → Events → merk `generate_lead`, `brief_submit` og `terms_accept` som **Key events** (tidligere «conversions»).
8. Google Search Console: send inn `https://www.filigranadigital.no/sitemap.xml`.

Hvis du ikke vil importere: lag tag «Google-tag» (ID = ditt G-…) på «Initialization – All Pages», og tre GA4-hendelsestagger (event name = hendelsene over) med utløsere av typen «Custom event» med samme navn.
