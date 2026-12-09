---
layout: privacy
languages: [de]
noindex: true
sitemap: false
app_id: bubble
title_key: privacy
permalink: /bubble/privacy/
draft_title: "Entwurf – nicht zur Veröffentlichung freigegeben"
draft_notice: "Diese Arbeitsfassung ist keine endgültige Datenschutzerklärung. Sie enthält ausdrücklich offene Prüfpunkte und ungeprüfte Bestandsangaben. Bitte nicht als freigegebenes Rechtsdokument oder für App-Store-Einträge verwenden."
---
## Verantwortlicher und Prüfstand

Verantwortlicher für Bubble ist die **mehr.wert Software und IT Beratung GmbH**, erreichbar unter **kontakt@mehrwert.tech**. **Vor Freigabe zu ergänzen:** aktuelle vollständige Postanschrift und gegebenenfalls Kontaktdaten eines Datenschutzbeauftragten. Die Privatanschrift aus der myWork-Vorlage wird nicht übernommen.

Dieser Entwurf folgt der Gliederung der myWork-Vorlage. Grundlage der technischen Angaben ist der am 8. Dezember 2026 eingesehene lokale Quellcode des Projekts SafeHaven, dessen Zuordnung zu Bubble vom Inhaber bestätigt wurde. Die Übereinstimmung mit der später ausgelieferten Version und das tatsächliche Laufzeitverhalten sind noch zu prüfen.

## Zusammenfassung der wichtigsten Punkte

Bubble ist eine macOS-Systemerweiterung zur DNS-Filterung. Sie prüft angefragte Domains anhand ausgewählter Filterlisten und persönlicher Sperr- und Erlaubnislisten. Optionale Kategorien betreffen unter anderem soziale Medien und Inhalte für Erwachsene.

Der geprüfte Code enthält lokale Regelverarbeitung und Speicherung, aber auch externe DNS-Anfragen und Filterlisten-Downloads. **Bubble wird deshalb weder als vollständig lokal arbeitend noch als anonym oder protokollierungsfrei beschrieben.**

## 1. Welche Informationen werden verarbeitet?

Die DNS-Verarbeitung umfasst die angefragten Domainnamen und DNS-Nachrichten. Die Konfiguration enthält unter anderem gewählte Filterlisten, benutzerdefinierte Listen-URLs, eigene Sperren, Erlaubnisse, Ausnahmen und DNS-Einstellungen. Je nach Funktion können außerdem Zeitpunkte, Blockierungsgründe, Zähler und Browser-Kennungen verarbeitet werden.

Domainnamen und eigene Listen können Rückschlüsse auf Interessen oder Aktivitäten zulassen. Der pauschale Ausschluss sensibler Informationen aus der myWork-Vorlage wird daher nicht übernommen.

### Technisch notwendige Berechtigungen

Die geprüfte macOS-Konfiguration sieht die Installation einer Systemerweiterung, DNS-Proxy-/Netzwerkfilter-Funktionen, ausgehenden Netzwerkzugriff und einen gemeinsamen Datenbereich von App und Erweiterung vor. Die erforderlichen Freigaben und ihre Folgen sind für den konkreten Vertriebsweg noch abschließend zu dokumentieren. Betriebssystemfreigaben sind nicht automatisch eine datenschutzrechtliche Einwilligung.

## 2. Zu welchen Zwecken werden Informationen verarbeitet?

Die Verarbeitung dient der Anwendung der ausgewählten Domainregeln, der DNS-Auflösung, dem Laden und Aktualisieren von Filterlisten sowie der Anzeige von Filterergebnissen und Betriebszuständen. Der Code enthält außerdem Diagnosefunktionen und eine optionale Sperre für Änderungen an Einstellungen.

Bei einer Support-E-Mail werden die mitgeteilten Kontaktdaten und Nachrichteninhalte zur Bearbeitung bereitgestellt. **Offen:** vollständige Zweckzuordnung, Supportdienstleister, Zugriffsberechtigte und mögliche weitere Verarbeitung in der ausgelieferten Version.

## 3. Auf welcher Rechtsgrundlage erfolgt die Verarbeitung?

**Vor Freigabe festzulegen:** Rechtsgrundlagen und Verantwortlichkeiten für App-Betrieb, DNS-Weiterleitung, Listenabrufe, Diagnosen, mögliche Kauf-/Abonnementabwicklung und Support. Dabei sind Vertragsbezug, gegebenenfalls berechtigte Interessen samt Abwägung und gegebenenfalls erforderliche Einwilligungen getrennt zu prüfen. Der Entwurf behauptet keine pauschale Einwilligung durch Installation oder Nutzung.

## 4. Wann und mit wem werden Informationen geteilt?

### DNS-Dienste

Der geprüfte Code leitet nicht blockierte bzw. ausgenommene DNS-Anfragen an einen Resolver weiter. Vorgesehen sind DNS-over-HTTPS, DNS-over-TLS und Systemresolver. Der Anbieterkatalog enthält Quad9, Cloudflare und Mullvad sowie die Möglichkeit eigener Endpunkte; die Ausgangskonfiguration verwendet DNS-over-HTTPS mit Quad9.

Der Code enthält einen Ausweichpfad zwischen verschlüsseltem DNS-Dienst und Systemresolver. Systemresolver-Anfragen werden über DNS auf Port 53 gesendet und sind nicht durch DNS-over-HTTPS oder DNS-over-TLS geschützt. Die tatsächlich gewählten Einstellungen und Fehlerfälle beeinflussen somit Empfänger und Übertragungsweg. Resolver können die empfangenen DNS-Anfragen und Verbindungsdaten verarbeiten. Verschlüsselte Übertragung bedeutet keine Anonymität gegenüber dem empfangenden Dienst.

### Filterlisten

Aktivierte Listen werden über HTTPS heruntergeladen. Die geprüften Quellen umfassen pgl.yoyo.org, raw.githubusercontent.com und teilweise einen Spiegel auf gitlab.com. Bei eigenen Listen bestimmt die eingegebene URL weitere Empfänger. Listenanbieter bzw. Hostingdienste erhalten beim Abruf technisch erforderliche Verbindungsdaten; deren konkrete Protokollierung und Speicherdauer wurden nicht geprüft.

### Weitere Dienste

Der Quellcode enthält StoreKit-Komponenten zur Prüfung von Kauf-/Abonnementberechtigungen. Ob diese im endgültigen Vertriebsmodell genutzt werden, ist offen. Auch E-Mail-Anbieter und mögliche Diagnoseübermittlungen sind zu erfassen.

**Vor Freigabe zu ergänzen:** rechtliche Identität und Rolle der tatsächlich eingesetzten Empfänger, Datenschutzinformationen, Empfängerländer, Auftragsverarbeitung sowie gegebenenfalls Drittlandübermittlungen und Garantien. Aus dem Quellcode lässt sich keine pauschale Zusage über das Verhalten Dritter ableiten.

## 5. Wie lange werden Informationen gespeichert oder protokolliert?

Der geprüfte Code speichert Konfiguration und aufbereitete Filterlisten im gemeinsamen Datenbereich auf dem Mac. Für die Blockierungsanzeige gibt es einen Arbeitsspeicher-Puffer mit bis zu 200 Ereignissen; diese enthalten Zeitpunkt, Domain und Blockierungsquelle. Statistische Zähler werden in einem gleitenden 15-Minuten-Fenster geführt. Diese konkreten Puffer sind nach dem eingesehenen Code flüchtig, nicht jedoch sämtliche App-Daten.

Zusätzlich existieren Betriebssystemprotokolle. Bei aktivierter Debug-Protokollierung können Entscheidungen mit Domainbezug geloggt werden; Domainwerte sind im Code als privat markiert. Diese Markierung ist keine Garantie, dass Diagnosen oder Aufzeichnungen unter allen Systemeinstellungen anonym bleiben. Die genaue Aufbewahrung, Zugriffsmöglichkeit und mögliche Weitergabe von Systemprotokollen ist noch zu prüfen.

**Offen:** Löschung von Konfiguration, Listen, Kaufstatus, optionalem Sperrstatus, Exporten oder Supportdaten; Verhalten bei Deinstallation; Auswirkungen von Gerätesicherungen. Die Puffergrößen ersetzen kein vollständiges Löschkonzept.

## 6. Wie werden Informationen geschützt?

Im Code sind unter anderem HTTPS-Listenabrufe, verschlüsselte DNS-Übertragungsoptionen, App-Sandbox-Berechtigungen und lokale Zugriffsbeschränkungen vorgesehen. Daraus folgt keine vollständige Sicherheitsgarantie. Insbesondere sind Ausweichwege zum Systemresolver, Diagnoseaufzeichnungen, tatsächlich signierte Berechtigungen und Zugriffsschutz in der ausgelieferten App zu prüfen.

Es wird keine rein lokale Verarbeitung, vollständige Anonymität, durchgängige Verschlüsselung aller Vorgänge oder umfassender Schutz vor sämtlichen Gefahren zugesichert.

## 7. Welche Datenschutzrechte bestehen?

Soweit die DSGVO anwendbar ist, können unter den jeweiligen gesetzlichen Voraussetzungen Rechte auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch bestehen. Eine Einwilligung kann mit Wirkung für die Zukunft widerrufen werden; die vorherige rechtmäßige Verarbeitung bleibt davon unberührt. Es besteht außerdem ein Beschwerderecht bei einer Datenschutzaufsichtsbehörde.

Anfragen richten Sie an **kontakt@mehrwert.tech**. **Offen:** zuständige Aufsichtsbehörde und Verfahren für Daten, die ausschließlich auf dem Gerät oder bei eigenständig verantwortlichen DNS-/Listenanbietern vorliegen.

## 8. Tracking und Do-Not-Track

Das Filtern bekannter Tracking-Domains ist von einer möglichen Datenerhebung durch die App selbst zu unterscheiden. Die Prüfung einzelner Quellcodebereiche ist kein vollständiger Nachweis für das Fehlen von Telemetrie, Analyse-SDKs, Crash-Berichten oder sonstigen Übermittlungen. Die vollständige Release-Version einschließlich Abhängigkeiten und Diagnoseoptionen ist zu prüfen. Es wird keine allgemeine Unterstützung eines DNT-Signals behauptet.

## 9. Weitere regionale Datenschutzrechte

Anwendungsbereich und zusätzliche Pflichten außerhalb der EU sind vor Veröffentlichung anhand der tatsächlichen Vertriebsgebiete zu bestimmen. Die internationalen Standardpassagen aus der myWork-Vorlage werden nicht pauschal übernommen.

## 10. Aktualisierung dieser Erklärung

Diese Fassung ist ein nicht freigegebener Entwurf vom 8. Dezember 2026. Vor Veröffentlichung sind App-Version, Datenflüsse und Rechtsprüfung abzugleichen. Erst eine gesondert freigegebene Fassung darf als endgültige Erklärung verwendet werden.

## 11. Kontakt

**mehr.wert Software und IT Beratung GmbH**  
E-Mail: **kontakt@mehrwert.tech**  
Die vollständige aktuelle Postanschrift ist vor Freigabe zu ergänzen.

## 12. Daten überprüfen, ändern oder löschen

Eigene Sperren, Erlaubnisse und Listenauswahl sind Teil der App-Konfiguration. Die genauen Bedienwege zum Ändern, Zurücksetzen und Löschen aller gespeicherten Daten müssen anhand der Release-Version beschrieben werden. Für weitergehende Anfragen verwenden Sie die genannte Kontaktadresse. Eine vollständige Löschung auch bei DNS-, Listen- oder E-Mail-Anbietern durch Deinstallation wird nicht behauptet.
