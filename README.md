# apps.mehrwert.tech

Eigenständiger Produktauftritt mit Jekyll, Deutsch unter `/`, Englisch unter `/en/`.
Bubble, myWork und myMoney – in dieser Reihenfolge auf Startseite und im Menü.
Gemeinsame Templates und getrennte app-spezifische Rechtsbereiche.

**Stand:** lokal gebaut und automatisiert geprüft. Kein Push oder Deployment.
Vor Veröffentlichung fehlen insbesondere Rechtsfreigaben, Original-App-Icons und
visuelle Browserabnahme. Bubble-Stand: [Integration und offene Punkte](docs/bubble-integration.md).
Details zur ursprünglichen Grundlage: [Projektübergabe](docs/project-handover.md).

## Lokal entwickeln

Ruby 3.3+ mit Bundler und Python 3 verwenden. Nicht das veraltete macOS-System-Ruby.
Die vorhandene lokale Umgebung wurde mit Ruby 4.0.6 und Jekyll 4.3.3 geprüft.

```sh
bundle install
bundle exec jekyll serve --host 127.0.0.1 --port 4000
```

Dann `http://127.0.0.1:4000/` und `/en/` öffnen. Auf diesem Mac bei Bedarf vorab:
`export PATH="/opt/homebrew/opt/ruby/bin:$PATH"`.

```sh
bundle exec jekyll build
python3 scripts/check-site.py
bundle exec jekyll build --config _config.yml,_config.preview.yml --baseurl /apps-preview --destination /tmp/apps-preview
python3 scripts/check-site.py /tmp/apps-preview --baseurl /apps-preview --preview
```

Der Build benötigt keine API-Abfragen. Bilder, Fonts und Skript liegen lokal.
Der Lockfile stammt aus dem Hauptprojekt, wurde auf die verwendeten Gems reduziert
und lokal aufgelöst. Die CI baut auf macOS mit Ruby 3.3; sie wurde noch nicht remote ausgeführt.

## Inhalte pflegen

- `_apps/*.md`: stabile App-ID, Sortierung, Bildmaße, optionale Icon-/Download-/Supportdaten.
- `_i18n/de.yml`, `_i18n/en.yml`: Produkttexte, UI, SEO, FAQ und Navigation.
- `_layouts/app.html`: gemeinsame Produktseite; Abschnitte ohne Inhalte entfallen.
- `_includes/`: Navigation, Header, Footer und Rechtslinks.
- `assets/scss/`: vorhandene Markenvariablen und benötigte Produkt-Komponenten.
- `legal/`: sprachspezifische Rechtstexte und Support-Routen mit stabilen URLs unter `/<app-id>/privacy/`, `terms/`, `support/`, `provider/`.

DE/EN verwenden identische Schlüssel und Array-Strukturen. Der Build bricht bei
Strukturabweichungen ab. Keine stillen deutschen Fallbacks auf englischen Seiten.
Inhaltlich fehlende Dokumente erhalten einen ehrlich übersetzten Verfügbarkeitshinweis.
Rechtstexte in `legal/<app-oder-website>/<dokumenttyp>/de.md` und `en.md` pflegen;
Originalwortlaut und Sprachkennzeichnung erhalten, keine automatischen Rechtsübersetzungen.

Die App-Menüs trennen Produktlink und aufklappbares Untermenü. Native `details`
funktionieren auch ohne JavaScript. `terms_available: true` in den App-Daten
blendet Nutzungsbedingungen erst ein, wenn der vorhandene `terms/`-Pfad mit
einem freigegebenen Dokument befüllt ist. Derzeit bleiben diese Einträge ausgeblendet.

`provider_candidate` ist ausschließlich interne Arbeitsinformation. Erst nach
Verifikation und vollständigem freigegebenem Text als Anbieterinformation ausgeben.
Keine pauschale Zuordnung aller Apps zur GmbH.

## Neue App ergänzen

1. `_apps/bubble.md` (mit Zusatzabschnitten) oder `_apps/mywork.md` als Muster kopieren; dauerhafte `app_id`, Dateiname und Reihenfolge festlegen.
2. In beiden Sprachdateien `apps.<app_id>` mit `name`, `category`, `tagline`, `description`,
   `intro`, `image_alt`, `benefits`, `features`, `faq` ergänzen. Unbekannte Listen bleiben `[]`.
3. Originalbilder unter `assets/images/apps/` ablegen. `image`, `image_width`, `image_height`
   setzen. Ein echtes App-Icon kann über `icon: /assets/images/apps/name-icon.png` ergänzt werden.
4. Nur bestätigte `store_url` und `support_email` setzen. `unannounced: true` für reine Vorschauen.
5. Die Markdown-Dokumente und die gemeinsame Support-Seite unter `legal/<app-id>/` nach vorhandenem Muster anlegen.
6. Build und Prüfer ausführen, beide Sprachen im Browser prüfen.

Navigation, Portfolio und Rechtsübersicht werden automatisch aus der Collection erzeugt.
Keine Templateänderung für neue Apps erforderlich. Bubble verwendet die dauerhafte Route
`/bubble/`; die unveröffentlichte `/new-app/`-Vorschau wurde ersetzt.
App-Store-Rechtslinks erst nach Freigabe der zugehörigen Dokumente veröffentlichen.

## Hosting vorbereiten

`_config.yml` und `CNAME` enthalten `apps.mehrwert.tech`. Die Hauptwebsite nutzt einen
separaten Branch für statische GitHub-Pages-Ausgabe. Auch hier muss Jekyll **vor** dem
Hochladen bauen: GitHub Pages im Safe Mode unterstützt das Mehrsprachen-Plugin nicht.

`.github/workflows/build.yml` prüft auf Pull Requests bzw. manuellen Start. Der Workflow
hat ausschließlich Leserechte und veröffentlicht nichts. Kein Push-Trigger, kein DNS-Zugriff.
Nach gesonderter Freigabe kann ausschließlich der frisch geprüfte Inhalt von `_site`
auf den gewählten statischen Host übernommen werden. Bei GitHub Pages gehört eine
`.nojekyll` in die erzeugte Ausgabe. Hostingziel, HTTPS und Deploymentmechanik sind noch festzulegen.

Vorschauen mit `_config.preview.yml` bauen: `noindex, nofollow` auf allen Seiten,
kein produktiver CNAME. Das ist kein Zugriffsschutz. Produktion stets neu ohne
Vorschaukonfiguration bauen. Der Server muss nicht vorhandene URLs mit Status 404
und `404.html` ausliefern; die englische 404 ist zusätzlich unter `/en/404.html` vorhanden.

## Qualitätsprüfung

Der Prüfer kontrolliert alle HTML-Seiten, Sprachpartner, Canonicals, Metadaten,
interne Links/Anker, lokale Bildabmessungen, Sitemap, Indexierung und nicht auszuliefernde
Projektverzeichnisse. Er ersetzt keine Accessibility- oder Browserprüfung.

Manuelle Abnahme bei 320, 390, 768 und 1440 px, jeweils DE/EN:

- Kein horizontaler Überlauf, lesbare Produktbilder, Navigation ohne Überdeckung.
- Tab/Shift-Tab, Enter/Space für Menüs und FAQ, Escape zum Schließen.
- Sichtbarer Fokus, Skip-Link, Sprachwechsel auf derselben Seite.
- Download-, Support- und Rechtslinks; Bedienung auch ohne JavaScript.
- 200-%-Zoom und VoiceOver; ausreichende Kontraste.

Die lokale Ausführungsumgebung blockiert Server-Sockets. Browser-/Responsive-Abnahme
ist deshalb noch offen; der erfolgreiche Build ist kein Nachweis dafür.

## Bubble pflegen

Die Produktseite nutzt das eigene Layout `_layouts/bubble.html` (Landingpage im
mehr.wert-Design, Styles in `assets/scss/_bubble.scss`, Icons in `_includes/bubble-icon.html`).
Texte stehen je Sprache unter `bubble_detail`; `apps.bubble` liefert weiterhin Name,
SEO-Titel, Beschreibung und Portfolio-Kachel. Bilder liegen unter `assets/images/apps/bubble/`.
Wording: Bubble *blockiert* Adressen – nicht „filtern“ (wird von `check-bubble.py` geprüft).
Alle Download-CTAs führen auf `#download`, bis `store_url` in `_apps/bubble.md` gesetzt ist;
danach verlinken sie auf den Mac App Store (Statusprüfung in `check-bubble.py` dann anpassen).

Ältere Bubble-Bausteine (`benefits`, `about`, `gallery`, `explanation` …) in `apps.bubble`
werden vom neuen Layout nicht mehr gerendert.

Quelle: `docs/Bubble_Website-Texte_Entwurf.md` (unverändert).
Zusätzliche optionale Textblöcke in `apps.bubble`: `card`, `assets`, `about`,
`gallery`, `audience`, `explanation`, `download` und `seo_title`.
Die gemeinsame App-Vorlage rendert diese nur bei vorhandenen Inhalten.

- `featured: true` hebt die Portfolio-Kachel hervor.
- `asset_placeholders: true` zeigt klar beschriftete Icon-/Screenshot-Platzhalter.
- `icon` und `image` samt Bildmaßen ersetzen die Platzhalter automatisch.
- `screenshots` in `_apps/bubble.md` enthält später `lists`, `rules`, `categories`;
  je Eintrag `image`, `width`, `height`. Die Bildbeschreibung steht je Sprache in
  `gallery.items[].title` und ist beim Einsetzen echter Bilder auf den Bildinhalt anzupassen.
- `download_url` erst nach bestätigter Verfügbarkeit setzen. Bis dahin führt der
  Hero-CTA zum sichtbaren Download-Status, ohne einen Download zu versprechen.
- `support_email` erst nach Bestätigung setzen.
- Bubble-Rechtsentwürfe sind `noindex` und nicht in der Sitemap. Diese Flags erst
  nach Einsetzen freigegebener Texte entfernen; Prüfskript entsprechend aktualisieren.

Zusätzlicher Check: `python3 scripts/check-bubble.py _site`.
Er prüft die gewünschte Reihenfolge sowie den derzeit offenen Download-Status.
Bei Freigabe eines Downloads muss diese Statusprüfung gezielt aktualisiert werden.

## Datenschutzentwürfe

Die drei App-Datenschutzerklärungen liegen als **nicht freigegebene Entwürfe** unter
`legal/<app-id>/privacy/{de,en}.md`. Das Front Matter legt Sprache und Permalink fest.
Das Layout `privacy` zeigt den Entwurfshinweis aus der jeweiligen Markdown-Datei.
Alle sechs Datenschutzseiten sind `noindex` und aus den Sitemaps ausgeschlossen.

Quelle, Codebefunde und offene Freigabepunkte: [Datenschutzprüfung](docs/privacy/review.md).
Die deutsche myWork-Bestandsfassung bleibt als ungeprüfter Alttext erhalten; neue
Prüfhinweise stehen davor. Keine dieser Fassungen als endgültige Erklärung verwenden.
