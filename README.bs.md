<!-- synced-with: README.md@db599ce8 -->
<div align="center">
  <a href="https://zsvirt.io">
    <img
      src="https://raw.githubusercontent.com/zsvirt/.github/main/assets/zsvirt-logo.jpg"
      alt="ZSvirt logotip"
      width="180"
    >
  </a>
  <p align="center">
    <a
      href="https://trendshift.io/repositories/156451?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-156451"
      target="_blank"
      rel="noopener noreferrer"><img
        src="https://trendshift.io/api/badge/trendshift/repositories/156451/daily?language=Java"
        alt="ZSvirt Java dnevno – Trendshift"
        width="250"
        height="55"
      /></a> <a href="https://trendshift.io/repositories/156451?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-156451"
       target="_blank"
       rel="noopener noreferrer"><img
        src="https://trendshift.io/api/badge/trendshift/repositories/156451/weekly?language=Java"
        alt="ZSvirt Java sedmično – Trendshift"
        width="250"
        height="55"
      /></a>&nbsp;&nbsp;
  </p>
  <h1 align="center">
    Virtualizacija otvorenog koda
    <br>
    Spremna za preduzeća, vođena zajednicom
  </h1>

  <p align="center">
    <a href="https://zsvirt.io">
      <img
        src="https://img.shields.io/badge/Web-stranica-0F62FE?style=flat-square&logo=googlechrome&logoColor=white"
        alt="Web-stranica"
      >
    </a>
    <a href="https://zsvirt.io/en/docs">
      <img
        src="https://img.shields.io/badge/Dokumentacija-7C3AED?style=flat-square&logo=readthedocs&logoColor=white"
        alt="Dokumentacija"
      >
    </a>
    <a href="https://demo.zsvirt.io/">
      <img
        src="https://img.shields.io/badge/Demo%20u%C5%BEivo-16A34A?style=flat-square&logo=internetcomputer&logoColor=white"
        alt="Demo uživo"
      >
    </a>
    <a href="https://zsvirt.io/download">
      <img
        src="https://img.shields.io/badge/Preuzimanje-F97316?style=flat-square&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0iI2ZmZiIgZD0iTTUgMjBoMTR2LTJINXYyem0xNC05aC00VjNIOXY4SDVsNyA3IDctN3oiLz48L3N2Zz4%3D"
        alt="Preuzimanje"
      >
    </a>
    <a href="https://docs.zsvirt.io/en/docs/user-guide/release-notes/1-2-0">
      <img
        src="https://img.shields.io/badge/Napomene%20o%20izdanju-v1.2.0-0D9488?style=flat-square&logo=github&logoColor=white"
        alt="Napomene o izdanju ZSvirt 1.2.0"
      >
    </a>
  </p>

  <p align="center" dir="ltr">
    <a href="./README.md">English</a> |
    <a href="./README_zh.md">简体中文</a> |
    <a href="./README.zht.md">繁體中文</a> |
    <a href="./README.ko.md">한국어</a> |
    <a href="./README.de.md">Deutsch</a> |
    <a href="./README.es.md">Español</a> |
    <a href="./README.fr.md">Français</a> |
    <a href="./README.it.md">Italiano</a> |
    <a href="./README.da.md">Dansk</a> |
    <a href="./README.ja.md">日本語</a> |
    <a href="./README.pl.md">Polski</a> |
    <a href="./README.ru.md">Русский</a> |
    <strong>Bosanski</strong> |
    <a href="./README.ar.md">العربية</a> |
    <a href="./README.no.md">Norsk</a> |
    <a href="./README.br.md">Português (Brasil)</a> |
    <a href="./README.th.md">ไทย</a> |
    <a href="./README.tr.md">Türkçe</a> |
    <a href="./README.uk.md">Українська</a> |
    <a href="./README.bn.md">বাংলা</a> |
    <a href="./README.gr.md">Ελληνικά</a> |
    <a href="./README.vi.md">Tiếng Việt</a>
  </p>
</div>

> **Isprobajte odmah — bez fizičkog hardvera.** Preuzmite [qcow2 ili OVA sliku](https://zsvirt.io/download), pokrenite je kao VM na VMwareu, VirtualBoxu, KVM-u ili hostu u oblaku (ugniježđena virtualizacija) i postavite IP adresu. ZSvirt upravljački čvor je spreman. Pogledajte [Pokretanje ZSvirt unutar VM-a](https://zsvirt.io/en/docs/quick-start/nested-virtualization-management-node) ili [Brzi početak](https://zsvirt.io/en/docs/quick-start).

## Šta je ZSvirt?
ZSvirt donosi ZSphere virtualizacijski pogon kompanije [ZStack](https://www.zstack-cloud.com/), dokazan u poslovnim okruženjima, u svijet otvorenog koda. Uz podršku iskusnog infrastrukturnog dobavljača [ZStack](https://www.zstack-cloud.com/), ZSvirt nudi laganu, skalabilnu platformu za pokretanje i upravljanje virtualnim mašinama bez vezivanja za dobavljača.

Instalirajte upravljački čvor, povežite KVM hostove i upravljajte VM-ovima, klasterima, pohranom i mrežama putem web-interfejsa, RESTful API-ja (uz Terraform i Go/Python/Java SDK-ove) ili CLI-ja. Ugrađeni alati za VMware migraciju podržavaju online migraciju, OVF uvoz i VMDK otpremanje.

## 🗣️ Izgovor

Čuli smo da se „ZSvirt" u zajednici izgovara na nekoliko različitih načina i nijedan nije pogrešan. Naš predlog: spojite **Z** i **S** u jedan glas, tako da ime zvuči kao **"Z-s Virt"** — blizu "zeese Virt" (otprilike „ziis virt").

Tu živi i razigrani duh imena: pročitano kao jedan glas, ono kaže **"This is Virtualization"** — što je suštinska ideja projekta. Ako vam je draže čitati ga slovo po slovo kao **"Z-S-virt,"** — i to je sasvim u redu. Izgovarajte ga onako kako vam je najprirodnije.

## Pregled proizvoda

<details open>
  <summary>
    <strong>📊 KONTROLNA PLOČA — Objedinjeni pregled operacija</strong>
  </summary>

  <br>

  <p align="center">
    <a href="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-dashboard.png">
      <img
        src="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-dashboard.png"
        alt="ZSvirt pregled operacija"
        width="100%"
      >
    </a>
  </p>
</details>

<br>

<details>
  <summary>
    <strong>🗂️ INVENTAR — Centralizirano upravljanje infrastrukturom</strong>
  </summary>

  <br>

  <p align="center">
    <a href="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-inventory.png">
      <img
        src="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-inventory.png"
        alt="ZSvirt inventar infrastrukture"
        width="100%"
      >
    </a>
  </p>
</details>

<br>

<details>
  <summary>
    <strong>🔄 UPRAVLJANJE MIGRACIJAMA — Migracija radnih opterećenja</strong>
  </summary>

  <br>

  <p align="center">
    <a href="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-migration-management.png">
      <img
        src="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-migration-management.png"
        alt="ZSvirt upravljanje migracijama"
        width="100%"
      >
    </a>
  </p>
</details>

## Demo uživo

[ZSvirt demo](https://demo.zsvirt.io/) je besplatno hostovano okruženje za isprobavanje ZSvirt online, bez instalacije i registracije. Otvorite link i kliknite **Demo Login** da istražite platformu.

## Arhitektura

ZSvirt koristi modularnu arhitekturu koja obuhvata upravljanje virtualizacijskim resursima, upravljački sloj, usluge proširenja i operativne alate.

Osnovne mogućnosti uključuju:

- **Virtualizacija računarstva**: upravljanje hostovima, klasterima, virtualnim mašinama, slikama i životnim ciklusima.
- **Mrežna virtualizacija**: virtualne mreže, mrežne usluge, sigurnosne grupe i povezane funkcije.
- **Virtualizacija pohrane**: primarna i rezervna pohrana, volumeni, snimci stanja i upravljanje resursima pohrane.
- **Upravljački sloj**: API okvir, model dozvola, događaji, alarmi, revizija i rad sistema.
- **Usluge proširenja**: migracija, oporavak od katastrofe, nadzor, kvote, kontrola pristupa i poslovne operacije.
- **Alati i integracije**: instalacija, dijagnostika, migracija, automatizacijske skripte, agenti, CLI i integracija vanjskih sistema.

Softverska arhitektura naglašava asinhronost, rad bez stanja, proširivost i automatizaciju:

- **Asinhrona arhitektura**: asinhrone poruke, metode i HTTP pozivi smanjuju blokiranje i poboljšavaju propusnost sistema.
- **Usluge bez stanja**: pojedinačni zahtjevi ne zavise od stanja drugih zahtjeva, što olakšava skaliranje, oporavak i rad.
- **Proširivost putem dodataka**: horizontalno proširenje tipova resursa, poslovnih funkcija i integracija pomoću dodataka.
- **Pogon radnih tokova**: upravlja redoslijedom složenih operacija i podržava poništavanje promjena i oporavak pri greškama.
- **Oznake i upiti**: proširenje atributa, klasifikacija resursa, objedinjeni upiti i automatizirana orkestracija.
- **Automatizirana implementacija**: alati automatiziraju implementaciju, konfiguraciju i operacije, smanjujući složenost implementacije i održavanja.

<p align="center">
  <img
    src="./assets/zsvirt-architecture.svg"
    alt="ZSvirt arhitektura"
    width="100%"
  >
</p>

## Vodič za migraciju s VMwarea

Dok preduzeća preispituju strategije virtualizacije, migracija s VMwarea na druge platforme postaje važna za organizacije koje žele kontrolirati troškove, povećati fleksibilnost infrastrukture i osigurati dugoročnu operativnu stabilnost.

ZSvirt pruža migracijske funkcije i operativne alate za procjenu, planiranje i premještanje radnih opterećenja iz postojećih VMware okruženja na virtualizacijsku infrastrukturu zasnovanu na ZSvirt.

- [Vodič za migraciju s VMwarea](https://zsvirt.io/vmware-alternative/)

<p align="center">
  <a href="https://zsvirt.io/vmware-alternative/">
    <img
      src="https://github.com/ZSvirt/.github/blob/main/assets/zvirt-migrate.png?raw=true"
      alt="Migracija s VMwarea na ZSvirt"
      width="100%"
    >
  </a>
</p>

## Brzi početak

Najbrži način za procjenu ZSvirt je vodič za brzi početak u dokumentaciji. Vodi vas kroz pripremu računarskih, mrežnih i resursa pohrane, inicijalizaciju upravljačke usluge i kreiranje prve virtualne mašine.

Želite prvo probati u VM-u? Preuzmite [qcow2 ili OVA sliku](https://zsvirt.io/download) i pokrenite upravljački čvor unutar hipervizora — pogledajte [Pokretanje ZSvirt unutar VM-a](https://zsvirt.io/en/docs/quick-start/nested-virtualization-management-node).

🚀 [Brzi početak](https://zsvirt.io/en/docs/quick-start)<br>
▶️ [Video](https://youtu.be/LsSJlBRUvYw)

## Najbolje prakse
ZSvirt koristi isti poslovni pogon kao ZSphere i nasljeđuje dokazane rezultate kod globalnih klijenata prikazanih ispod.
<p align="center">
  <img
    src="https://github.com/ZSvirt/.github/blob/main/assets/zsvirt-partner-en.png?raw=true"
    alt="ZSvirt klijenti i partneri širom svijeta"
    width="100%"
  >
</p>

## Poređenje virtualizacijskih platformi

Poređenje Proxmox VE, VMware vSphere i ZSvirt

<p align="center">
  <img
    src="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-comparison.png"
    alt="Poređenje Proxmox VE i ZSvirt"
    width="100%"
  >
</p>

## Plan razvoja

#### 2. polovina 2026.

| Oblast | Planirani radovi |
|---|---|
| **Sigurnost** | Dodati šifriranje diskova VM-a<br>Dodati šifriranje migracije VM-a |
| **DRS i migracija VM-a** | Dodati fleksibilnije opcije migracije:<br>• Mogućnost migracije diskova pojedinačno<br>• Podrška za toplu i hladnu migraciju za SAN-na-SAN scenarij |
| **ZMigrate** | **ZMigrate 2.1**:<br>• Dodati prethodnu provjeru radi smanjenja rizika kod složenih migracija<br>• Jednostavniji i pametniji tokovi migracije |
| **Operacije** | Dodati metrike vremena CPU Ready VM-a, latencije čitanja/pisanja diska VM-a, stope gubitka mrežnih paketa i vremena CPU Ready hosta<br>Podržati detaljnije nivoe zapisnika za prosljeđivanje na vanjski syslog<br>Dodati nadzor NVMe i FC uređaja, uključujući IOPS i latenciju<br>Dodati ugrađene QXL upravljačke programe u VMTools za bolji prikaz i rezoluciju konzole VM-a |
| **Upravljanje inventarom** | Proširiti registraciju pohrane i VM-a na registraciju na istoj lokaciji |

## Upravljanje projektom

ZSvirt slijedi lagan model upravljanja otvorenim kodom koji definiše održavanje projekta, donošenje odluka i saradnju učesnika.

Dokument [GOVERNANCE.md](GOVERNANCE.md) opisuje projektne uloge, odgovornosti održavalaca, procese odlučivanja, upravljanje izdanjima i saradnju zajednice.

Kako zajednica raste, model može uključiti namjenske održavaoce, radne grupe i formalnije procese.

## Doprinos projektu

Pozdravljamo i cijenimo doprinose zajednice. Ispravke grešaka, poboljšanje dokumentacije, prijedlozi funkcija, testovi i dijeljenje praksi implementacije, migracije i rada unapređuju ZSvirt.

Novi učesnici mogu početi s dokumentacijom, prijavama problema, provjerom testova, iskustvima migracije ili diskusijama. Dobrodošla su i poboljšanja koda, alata i integracija.

Aktivni učesnici mogu dobiti priznanje kroz zahvale zajednice, napomene o izdanjima, liste saradnika ili buduće programe zajednice.

Prije doprinosa pročitajte:

- [CONTRIBUTING.md](CONTRIBUTING.md)

## Sigurnost

Postupak prijavljivanja ranjivosti opisan je u [SECURITY.md](SECURITY.md).

Nemojte prijavljivati sigurnosne ranjivosti kroz javne GitHub Issues ili Discussions.

## Licenca

ZSvirt je licenciran pod [GNU General Public License v3.0](LICENSE).

Neki repozitoriji ili komponente mogu sadržavati softver otvorenog koda trećih strana pod drugim licencama. Detalje provjerite u datotekama `LICENSE`, `NOTICE` i povezanim datotekama svakog repozitorija.

## Resursi

<table>
  <tr>
    <td width="50%">
      <h3>🌐 Web-stranica zajednice</h3>
      <p>Istražite ZSvirt funkcije, primjene, vijesti i resurse zajednice.</p>
      <a href="https://zsvirt.io"><strong>Posjetite stranicu →</strong></a>
    </td>
    <td width="50%">
      <h3>▶️ Videozapisi</h3>
      <p>Pogledajte predstavljanje ZSvirt i upoznajte njegove glavne mogućnosti.</p>
      <a href="https://youtu.be/c6pYmlIoPIU"><strong>Pogledajte video proizvoda →</strong></a>
    </td>
  </tr>

  <tr>
    <td width="50%">
      <h3>📝 Blog</h3>
      <p>Čitajte novosti o izdanjima, inženjerska iskustva i uvide u virtualizaciju.</p>
      <a href="https://zsvirt.io/blog"><strong>Čitajte blog →</strong></a>
    </td>
    <td width="50%">
      <h3>💬 GitHub Discussions</h3>
      <p>Postavljajte pitanja, dijelite ideje i povežite se sa ZSvirt zajednicom.</p>
      <a href="https://github.com/ZSvirt/zsvirt/discussions"><strong>Pridružite se diskusiji →</strong></a>
    </td>
  </tr>

  <tr>
    <td width="50%">
      <h3>▶️ YouTube</h3>
      <p>Pratite ZSvirt kanal za demonstracije, uputstva i ažuriranja proizvoda.</p>
      <a href="https://youtube.com/@ZSvirt"><strong>Pratite na YouTubeu →</strong></a>
    </td>
    <td width="50%">
      <h3>💼 LinkedIn</h3>
      <p>Pratite vijesti projekta, istaknute događaje zajednice i uvide iz industrije.</p>
      <a href="https://www.linkedin.com/in/zsvirt-community/"><strong>Pratite na LinkedInu →</strong></a>
    </td>
  </tr>

  <tr>
    <td width="50%">
      <h3>𝕏 X</h3>
      <p>Primajte najnovije ZSvirt najave i novosti zajednice.</p>
      <a href="https://x.com/ZSvirt"><strong>Pratite na X-u →</strong></a>
    </td>
    <td width="50%">
      <h3>🎮 Discord</h3>
      <p>Pridružite se ZSvirt zajednici da postavljate pitanja, dijelite ideje i upoznate druge korisnike.</p>
      <a href="https://discord.com/invite/KHsw63z9xA"><strong>Pridružite se na Discordu →</strong></a>
    </td>
  </tr>
</table>
