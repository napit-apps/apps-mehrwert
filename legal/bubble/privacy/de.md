---
layout: privacy
languages: [de]
noindex: true
sitemap: false
app_id: bubble
title_key: privacy
permalink: /bubble/privacy/
---
# Datenschutzerklärung für Bubble

Stand: 10. Dezember 2026

Diese Datenschutzerklärung beschreibt die Verarbeitung personenbezogener Daten bei der Nutzung von Bubble für macOS. Für den Besuch unserer Website gelten die dortigen Datenschutzhinweise.

## 1. Verantwortlicher und Kontakt

mehr.wert Software und IT Beratung GmbH  
Vertreten durch den Geschäftsführer Marcel Russ  
Schönbergstraße 15  
73230 Kirchheim unter Teck  
Deutschland

E-Mail: [kontakt@mehrwert.tech](mailto:kontakt@mehrwert.tech)

## 2. Das Wichtigste im Überblick

Bubble prüft Domainanfragen auf deinem Mac gegen die ausgewählten Filterregeln. Die Filterung und die Speicherung deiner Einstellungen und Statistiken erfolgen lokal. Wir betreiben keine eigenen Server für Bubble und erhalten weder deine DNS-Anfragen noch deine lokal gespeicherten Nutzungsdaten. Ein Bubble-Benutzerkonto ist nicht erforderlich. Bubble enthält keine Werbe-, Analyse- oder Crash-Reporting-Dienste und synchronisiert seine App-Daten nicht über einen eigenen Cloud-Dienst.

Für die Auflösung nicht blockierter Domains, den Download von Filterlisten und die Abwicklung von Käufen werden jedoch externe Dienste kontaktiert. Dabei entstehen die nachfolgend beschriebenen Datenübermittlungen.

## 3. Lokale Verarbeitung und Speicherdauer

Bubble verarbeitet auf deinem Gerät die angefragten Domainnamen, um zulässige Anfragen weiterzuleiten und Treffer in deinen Filterlisten zu blockieren. Website-Inhalte werden für diese Prüfung nicht benötigt.

Folgende Daten bleiben auf deinem Mac:

| Daten | Zweck und Speicherdauer |
| --- | --- |
| Einstellungen, eigene Regeln, Freigaben, Filterlisten und deren Quellen | Bereitstellung der gewählten Filterung; bis zur Änderung oder Löschung. Heruntergeladene Listen werden bei Aktualisierung ersetzt und beim Entfernen der Liste gelöscht. |
| Anzahl erlaubter und blockierter Anfragen je Tag | Lokale Statistik für die letzten 30 Tage; ältere Tageswerte werden verworfen. Die Tageswerte enthalten keine Domainnamen. |
| Kurzzeitstatistiken | Zähler für ein gleitendes Zeitfenster von 15 Minuten, ausschließlich im Arbeitsspeicher. |
| Zuletzt blockierte Domains mit Zeitpunkt | Höchstens 200 Einträge im Arbeitsspeicher; ältere Einträge werden ersetzt. Bei Neustart des Filters wird diese Liste gelöscht. |
| Hinweise auf Umgehungsversuche durch Browser | Höchstens 100 Ereignisse mit Browserkennung und Zeitpunkt im Arbeitsspeicher; Löschung beim Neustart des Filters. Verbindungsinhalte werden nicht gespeichert. |
| PIN-Schutz, sofern eingerichtet | Ein kryptografischer Prüfwert der PIN sowie Angaben zu Fehlversuchen und Sperrzeiten. Die PIN selbst wird nicht gespeichert. Der Prüfwert wird beim Entfernen der PIN oder bei der Deinstallation über die App gelöscht. |
| Testzeitraum und Nutzungsberechtigung | Beginn des Testzeitraums und Gültigkeitsdatum der Freischaltung. Das Datum des Testbeginns bleibt im macOS-Schlüsselbund auch nach einer Deinstallation erhalten, damit eine Neuinstallation keinen neuen Testzeitraum auslöst. |

Die Statistiken können innerhalb der App auf dem jeweiligen Gerät angezeigt werden. Eine Fernüberwachung oder Übermittlung an uns findet nicht statt.

Bubble schreibt außerdem technische Status- und Fehlermeldungen in das lokale macOS-Systemprotokoll. Dessen Aufbewahrung und Löschung werden von macOS verwaltet. Nur bei aktivierter Debug-Protokollierung werden auch Domainnamen protokolliert. Diese sind als privat gekennzeichnet und werden von macOS normalerweise unkenntlich gemacht; spezielle Entwicklerkonfigurationen können diese Schutzfunktion verändern. Protokolle werden nicht automatisch an uns gesendet.

**Löschung:** Einzelne Einstellungen und Regeln kannst du in der App ändern oder entfernen. Verwende zur Deinstallation zunächst die Deinstallationsfunktion der App und entferne anschließend die App. macOS löscht dabei nicht automatisch sämtliche Datencontainer. Einstellungen, Filterlisten, Tagesstatistiken und das Gültigkeitsdatum können zurückbleiben und müssen gegebenenfalls manuell entfernt werden. Auch das Datum des Testbeginns im Schlüsselbund und von macOS verwaltete Systemprotokolle werden durch das Entfernen der App nicht automatisch gelöscht. Bei Fragen zur vollständigen Entfernung erreichst du uns unter der oben genannten E-Mail-Adresse.

## 4. DNS-Dienste

Nicht lokal blockierte Domainanfragen werden zur Namensauflösung an den ausgewählten DNS-Dienst übermittelt. Standardmäßig ist dies **Quad9**. Die Verbindung erfolgt verschlüsselt über DNS-over-HTTPS oder DNS-over-TLS. Der DNS-Anbieter erhält dabei insbesondere den angefragten Domainnamen und die für die Verbindung erforderliche öffentliche IP-Adresse. Die Verschlüsselung schützt den Übertragungsweg; sie verbirgt die Anfrage nicht vor dem DNS-Anbieter.

Die App enthält außerdem Voreinstellungen für Cloudflare und Mullvad. Mullvad hat die Einstellung seines öffentlichen DNS-Dienstes zum 2. November 2026 bekanntgegeben; eine noch angezeigte Voreinstellung bedeutet daher keine Verfügbarkeit dieses Dienstes. Du kannst auch einen eigenen DNS-over-HTTPS-Dienst oder den Systemstandard verwenden. Maßgeblich sind der tatsächlich verwendete Dienst sowie dessen Datenschutzinformationen:

- [Quad9: Datenschutzinformationen](https://quad9.net/privacy/policy/)
- [Cloudflare: Datenschutz für den öffentlichen DNS-Resolver](https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/)
- [Mullvad: Informationen zum öffentlichen DNS-Dienst](https://mullvad.net/en/help/dns-over-https-and-dns-over-tls)

Für lokale und VPN-bezogene Namen, bestimmte Netzwerkausnahmen sowie die Erkennung von WLAN-Anmeldeseiten nutzt Bubble den DNS-Server des jeweiligen Netzwerks. Diese Anfragen erfolgen unverschlüsselt. Im Modus „Systemstandard“ gilt dies für sämtliche weitergeleiteten DNS-Anfragen. Empfänger ist dann der vom Betriebssystem beziehungsweise Netzwerk bereitgestellte DNS-Dienst.

Wir erhalten diese Anfragen nicht. Über die weitere Verarbeitung und Speicherdauer bei den DNS-Anbietern informieren deren jeweilige Datenschutzbestimmungen.

## 5. Download und Aktualisierung von Filterlisten

Bubble lädt ausschließlich aktivierte Filterlisten herunter. Die Standardlisten stammen von Peter Lowe und HaGeZi. Weitere auswählbare Listen stammen unter anderem von Sinfonietta. Downloads erfolgen über `pgl.yoyo.org` und GitHub (`raw.githubusercontent.com`); bei Ausfall der GitHub-Quelle kann für HaGeZi-Listen GitLab (`gitlab.com`) als Ersatzquelle verwendet werden. Bei eigenen Listen werden die von dir eingetragenen Adressen aufgerufen.

Die jeweiligen Anbieter erhalten technisch bedingt deine öffentliche IP-Adresse und Verbindungsdaten, insbesondere den Zeitpunkt und die angeforderte Listenadresse. Aus der Listenadresse kann die ausgewählte Filterkategorie hervorgehen. Deine lokalen Statistiken, eigenen Sperrregeln und besuchten Domains werden beim Listenabruf nicht mitgesendet.

Für die serverseitige Verarbeitung und Aufbewahrung von Zugriffsprotokollen sind die jeweiligen Anbieter verantwortlich. Weitere Informationen findest du bei [Peter Lowe](https://pgl.yoyo.org/), in der [Datenschutzerklärung von GitHub](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement) und in der [Datenschutzerklärung von GitLab](https://about.gitlab.com/privacy/). Bei selbst hinzugefügten Quellen gelten die Informationen des jeweiligen Betreibers.

## 6. App Store, Käufe und Abonnements

Download, Käufe und Abonnements werden über den Mac App Store und Apple abgewickelt. Apple verarbeitet dabei insbesondere die für dein Apple-Konto, die Zahlung und die Kaufabwicklung erforderlichen Daten in eigener Verantwortung.

Bubble prüft die Nutzungsberechtigung über Apples StoreKit direkt in der App und speichert lokal das erforderliche Gültigkeitsdatum. Personenbezogene Abodaten werden hierbei nicht an mehr.wert übertragen. Wir erhalten darüber insbesondere keine Zahlungsdaten oder Apple-Kontozugangsdaten.

Weitere Informationen: [Datenschutzrichtlinie von Apple](https://www.apple.com/legal/privacy/de-ww/).

## 7. Support per E-Mail

Wenn du uns kontaktierst, verarbeiten wir deine E-Mail-Adresse, den Inhalt deiner Nachricht und gegebenenfalls freiwillig übermittelte Anhänge zur Bearbeitung deiner Anfrage. Bubble fügt nicht automatisch Diagnoseprotokolle hinzu.

Unser E-Mail-Postfach wird von der STRATO GmbH, Deutschland, bereitgestellt. STRATO verarbeitet die E-Mails als Hostingdienstleister in unserem Auftrag. Weitere Informationen: [STRATO-Datenschutzhinweise](https://www.strato.de/datenschutz/).

Wir löschen Supportanfragen nach Abschluss des Falls. Soweit einzelne Inhalte gesetzlichen Aufbewahrungspflichten unterliegen, bewahren wir diese für die gesetzlich vorgeschriebene Dauer auf und löschen sie anschließend.

## 8. Zwecke und Rechtsgrundlagen

Soweit bei der Bereitstellung der Filterung, der gewählten DNS-Auflösung, dem Bezug aktivierter Filterlisten sowie der Prüfung von Testzeitraum und Abonnement personenbezogene Daten verarbeitet werden, dient dies der Erfüllung des Nutzungsvertrags nach Art. 6 Abs. 1 lit. b DSGVO. Ohne die hierfür erforderlichen Daten können die betreffenden Funktionen nicht bereitgestellt werden.

Technische Fehlerdiagnose und Schutz vor missbräuchlicher wiederholter Nutzung des Testzeitraums dienen unseren berechtigten Interessen an einem sicheren, funktionsfähigen und wirtschaftlichen App-Betrieb nach Art. 6 Abs. 1 lit. f DSGVO.

Supportanfragen mit Vertragsbezug bearbeiten wir nach Art. 6 Abs. 1 lit. b DSGVO, sonstige Anfragen aufgrund unseres berechtigten Interesses an ihrer Beantwortung nach Art. 6 Abs. 1 lit. f DSGVO. Gesetzlich erforderliche Aufbewahrung erfolgt nach Art. 6 Abs. 1 lit. c DSGVO.

Die Speicherung und der Zugriff auf Informationen auf deinem Gerät erfolgen, soweit sie für die ausdrücklich gewünschten App-Funktionen unbedingt erforderlich sind, auf Grundlage von § 25 Abs. 2 Nr. 2 TDDDG.

## 9. Verarbeitung außerhalb der EU und des EWR

Bei den direkten Verbindungen zu DNS-, Filterlisten- und App-Store-Anbietern kann eine Verarbeitung außerhalb der EU beziehungsweise des Europäischen Wirtschaftsraums stattfinden, insbesondere in der Schweiz und den USA. Quad9 hat seinen Sitz in der Schweiz; für die Schweiz besteht ein Angemessenheitsbeschluss der Europäischen Kommission.

GitHub und GitLab erläutern in den oben verlinkten Datenschutzerklärungen ihre Nutzung des EU-US Data Privacy Framework und von EU-Standardvertragsklauseln für internationale Übermittlungen. Informationen zu Verarbeitungsorten, einschlägigen Garantien und den Möglichkeiten, diese einzusehen oder anzufordern, findest du in den verlinkten Datenschutzinformationen der jeweiligen Anbieter. Bei selbst gewählten DNS-Diensten oder Filterlistenquellen hängen Empfänger und Verarbeitungsorte von deiner Auswahl ab.

## 10. Deine Rechte

Unter den gesetzlichen Voraussetzungen hast du das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung und Datenübertragbarkeit. Soweit eine Verarbeitung auf einer Einwilligung beruht, kannst du diese jederzeit mit Wirkung für die Zukunft widerrufen.

**Bei einer Verarbeitung auf Grundlage berechtigter Interessen kannst du aus Gründen, die sich aus deiner besonderen Situation ergeben, Widerspruch einlegen.**

Für die Ausübung deiner Rechte erreichst du uns unter [kontakt@mehrwert.tech](mailto:kontakt@mehrwert.tech). Auf ausschließlich lokal gespeicherte App-Daten haben wir keinen Zugriff; diese kannst du auf deinem Gerät verwalten und löschen. Für Datenverarbeitungen in eigener Verantwortung externer Anbieter kannst du dich auch unmittelbar an diese wenden.

Du kannst dich bei einer Datenschutzaufsichtsbehörde beschweren, insbesondere an deinem Aufenthaltsort, deinem Arbeitsplatz oder am Ort des vermuteten Verstoßes. Für uns zuständig ist der [Landesbeauftragte für den Datenschutz und die Informationsfreiheit Baden-Württemberg](https://www.baden-wuerttemberg.datenschutz.de/beschwerde/).

Eine automatisierte Entscheidungsfindung einschließlich Profiling im Sinne von Art. 22 DSGVO findet durch uns nicht statt.
