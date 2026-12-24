<!-- synced-with: README.md@db599ce8 -->
<div align="center">
  <a href="https://zsvirt.io">
    <img
      src="https://raw.githubusercontent.com/zsvirt/.github/main/assets/zsvirt-logo.jpg"
      alt="Logo ZSvirt"
      width="180"
    >
  </a>
  <p align="center">
    <a
      href="https://trendshift.io/repositories/156451?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-156451"
      target="_blank"
      rel="noopener noreferrer"><img
        src="https://trendshift.io/api/badge/trendshift/repositories/156451/daily?language=Java"
        alt="ZSvirt Java giornaliero – Trendshift"
        width="250"
        height="55"
      /></a> <a href="https://trendshift.io/repositories/156451?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-156451"
       target="_blank"
       rel="noopener noreferrer"><img
        src="https://trendshift.io/api/badge/trendshift/repositories/156451/weekly?language=Java"
        alt="ZSvirt Java settimanale – Trendshift"
        width="250"
        height="55"
      /></a>&nbsp;&nbsp;
  </p>
  <h1 align="center">
    Virtualizzazione open source
    <br>
    Pronta per le imprese, guidata dalla comunità
  </h1>

  <p align="center">
    <a href="https://zsvirt.io">
      <img
        src="https://img.shields.io/badge/Sito%20web-0F62FE?style=flat-square&logo=googlechrome&logoColor=white"
        alt="Sito web"
      >
    </a>
    <a href="https://zsvirt.io/en/docs">
      <img
        src="https://img.shields.io/badge/Documentazione-7C3AED?style=flat-square&logo=readthedocs&logoColor=white"
        alt="Documentazione"
      >
    </a>
    <a href="https://demo.zsvirt.io/">
      <img
        src="https://img.shields.io/badge/Demo%20online-16A34A?style=flat-square&logo=internetcomputer&logoColor=white"
        alt="Demo online"
      >
    </a>
    <a href="https://zsvirt.io/download">
      <img
        src="https://img.shields.io/badge/Download-F97316?style=flat-square&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0iI2ZmZiIgZD0iTTUgMjBoMTR2LTJINXYyem0xNC05aC00VjNIOXY4SDVsNyA3IDctN3oiLz48L3N2Zz4%3D"
        alt="Download"
      >
    </a>
    <a href="https://docs.zsvirt.io/en/docs/user-guide/release-notes/1-2-0">
      <img
        src="https://img.shields.io/badge/Note%20di%20rilascio-v1.2.0-0D9488?style=flat-square&logo=github&logoColor=white"
        alt="Note di rilascio di ZSvirt 1.2.0"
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
    <strong>Italiano</strong> |
    <a href="./README.da.md">Dansk</a> |
    <a href="./README.ja.md">日本語</a> |
    <a href="./README.pl.md">Polski</a> |
    <a href="./README.ru.md">Русский</a> |
    <a href="./README.bs.md">Bosanski</a> |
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

> **Provala subito, senza hardware fisico.** Scarica l’[immagine qcow2 o OVA](https://zsvirt.io/download), avviala come VM su VMware, VirtualBox, KVM o un host cloud (virtualizzazione annidata) e configura un IP: il nodo di gestione ZSvirt è pronto. Consulta [Eseguire ZSvirt in una VM](https://zsvirt.io/en/docs/quick-start/nested-virtualization-management-node) o la [Guida rapida](https://zsvirt.io/en/docs/quick-start).

## Che cos’è ZSvirt?
ZSvirt porta nel mondo open source il motore di virtualizzazione ZSphere di [ZStack](https://www.zstack-cloud.com/), collaudato in ambito aziendale. Supportata da [ZStack](https://www.zstack-cloud.com/), un affermato fornitore di infrastrutture, ZSvirt è una piattaforma leggera e scalabile per eseguire e gestire macchine virtuali senza vincoli verso un fornitore.

Installa un nodo di gestione, collega host KVM e gestisci VM, cluster, storage e reti tramite interfaccia web, API RESTful (con Terraform e SDK Go/Python/Java) o CLI. Sono integrati strumenti per la migrazione VMware: migrazione online, importazione OVF e caricamento VMDK.

## 🗣️ Pronuncia

In comunità abbiamo sentito pronunciare «ZSvirt» in modi diversi, e nessuno è sbagliato. Il nostro suggerimento: fondere la **Z** e la **S** in un unico suono, così il nome risulta **"Z-s Virt"** — vicino a "zeese Virt" (all’incirca «sis Vört»; il «Z-s» detto come una sola sillaba, come l’inizio di «zebra»).

È anche qui che vive lo spirito giocoso del nome: letto come un unico suono, dice **"This is Virtualization"**, che è l’idea centrale del progetto. Se preferisci leggerlo lettera per lettera come **"Z-S-virt,"**, va altrettanto bene. Dillo come ti viene più naturale.

## Panoramica del prodotto

<details open>
  <summary>
    <strong>📊 DASHBOARD — Panoramica unificata delle operazioni</strong>
  </summary>

  <br>

  <p align="center">
    <a href="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-dashboard.png">
      <img
        src="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-dashboard.png"
        alt="Panoramica operativa ZSvirt"
        width="100%"
      >
    </a>
  </p>
</details>

<br>

<details>
  <summary>
    <strong>🗂️ INVENTARIO — Gestione centralizzata dell’infrastruttura</strong>
  </summary>

  <br>

  <p align="center">
    <a href="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-inventory.png">
      <img
        src="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-inventory.png"
        alt="Inventario infrastrutturale ZSvirt"
        width="100%"
      >
    </a>
  </p>
</details>

<br>

<details>
  <summary>
    <strong>🔄 GESTIONE MIGRAZIONI — Migrazione dei carichi di lavoro</strong>
  </summary>

  <br>

  <p align="center">
    <a href="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-migration-management.png">
      <img
        src="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-migration-management.png"
        alt="Gestione migrazioni ZSvirt"
        width="100%"
      >
    </a>
  </p>
</details>

## Demo online

La [demo ZSvirt](https://demo.zsvirt.io/) è un ambiente ospitato gratuito per provare ZSvirt online, senza installazione né registrazione. Apri il link e fai clic su **Demo Login** per esplorare la piattaforma.

## Architettura

ZSvirt adotta un’architettura modulare basata sulla gestione delle risorse di virtualizzazione, sul piano di gestione, sui servizi di estensione e sugli strumenti operativi.

Le funzioni principali comprendono:

- **Virtualizzazione del calcolo**: gestione di host, cluster, macchine virtuali, immagini e cicli di vita.
- **Virtualizzazione di rete**: reti virtuali, servizi di rete, gruppi di sicurezza e funzioni correlate.
- **Virtualizzazione dello storage**: storage primario e di backup, volumi, snapshot e gestione delle risorse di archiviazione.
- **Piano di gestione**: framework API, modello di autorizzazioni, eventi, allarmi, audit e operazioni di sistema.
- **Servizi di estensione**: migrazione, ripristino di emergenza, monitoraggio, quote, controllo degli accessi e operazioni aziendali.
- **Strumenti e integrazioni**: installazione, diagnostica, migrazione, script di automazione, agenti, CLI e integrazione di sistemi esterni.

L’architettura software privilegia asincronia, assenza di stato, estensibilità e automazione:

- **Architettura asincrona**: messaggi, metodi e chiamate HTTP asincroni riducono i blocchi e aumentano la capacità di elaborazione.
- **Servizi senza stato**: ogni richiesta non dipende dallo stato di altre richieste, semplificando scalabilità, ripristino e gestione.
- **Estensibilità tramite plugin**: estensione orizzontale dei tipi di risorse, delle funzioni aziendali e delle integrazioni.
- **Motore di workflow**: gestisce l’ordine delle operazioni complesse e supporta rollback e ripristino in caso di errore.
- **Tag e query**: estensione degli attributi, classificazione delle risorse, query unificate e orchestrazione automatizzata.
- **Distribuzione automatizzata**: strumenti di automazione gestiscono distribuzione, configurazione e operazioni, riducendo la complessità di distribuzione e manutenzione.

<p align="center">
  <img
    src="./assets/zsvirt-architecture.svg"
    alt="Architettura ZSvirt"
    width="100%"
  >
</p>

## Guida alla migrazione da VMware

Mentre le imprese rivalutano le proprie strategie di virtualizzazione, migrare da VMware verso altre piattaforme diventa importante per controllare i costi, rendere flessibile l’infrastruttura e garantire stabilità operativa nel lungo periodo.

ZSvirt offre funzioni di migrazione e strumenti operativi per valutare, pianificare e trasferire carichi di lavoro da ambienti VMware esistenti a un’infrastruttura virtualizzata basata su ZSvirt.

- [Guida alla migrazione da VMware](https://zsvirt.io/vmware-alternative/)

<p align="center">
  <a href="https://zsvirt.io/vmware-alternative/">
    <img
      src="https://github.com/ZSvirt/.github/blob/main/assets/zvirt-migrate.png?raw=true"
      alt="Migrazione da VMware a ZSvirt"
      width="100%"
    >
  </a>
</p>

## Guida rapida

Il modo più rapido per valutare ZSvirt è seguire la guida rapida nella documentazione. Illustra come preparare risorse di calcolo, rete e storage, inizializzare il servizio di gestione e creare la prima macchina virtuale.

Preferisci iniziare in una VM? Scarica l’[immagine qcow2 o OVA](https://zsvirt.io/download) ed esegui il nodo di gestione in un hypervisor: consulta [Eseguire ZSvirt in una VM](https://zsvirt.io/en/docs/quick-start/nested-virtualization-management-node).

🚀 [Guida rapida](https://zsvirt.io/en/docs/quick-start)<br>
▶️ [Video](https://youtu.be/LsSJlBRUvYw)

## Buone pratiche
Basato sullo stesso motore aziendale di ZSphere, ZSvirt eredita i risultati comprovati presso i clienti di tutto il mondo illustrati di seguito.
<p align="center">
  <img
    src="https://github.com/ZSvirt/.github/blob/main/assets/zsvirt-partner-en.png?raw=true"
    alt="Clienti e partner ZSvirt nel mondo"
    width="100%"
  >
</p>

## Confronto tra piattaforme di virtualizzazione

Proxmox VE a confronto con VMware vSphere e ZSvirt

<p align="center">
  <img
    src="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-comparison.png"
    alt="Confronto tra Proxmox VE e ZSvirt"
    width="100%"
  >
</p>

## Roadmap

#### 2° semestre 2026

| Area | Attività pianificate |
|---|---|
| **Sicurezza** | Aggiungere la crittografia dei dischi delle VM<br>Aggiungere la crittografia della migrazione delle VM |
| **DRS e migrazione delle VM** | Aggiungere opzioni di migrazione più flessibili:<br>• Possibilità di migrare i dischi singolarmente<br>• Supporto alla migrazione a caldo e a freddo per lo scenario SAN to SAN |
| **ZMigrate** | **ZMigrate 2.1**:<br>• Aggiungere un controllo preliminare per ridurre i rischi nelle migrazioni complesse<br>• Flussi di migrazione più semplici e intelligenti |
| **Operazioni** | Aggiungere metriche di tempo CPU Ready della VM, latenza di lettura/scrittura del disco della VM, tasso di perdita di pacchetti di rete e tempo CPU Ready dell'host<br>Supportare livelli di log più granulari nell'inoltro a syslog esterni<br>Aggiungere il monitoraggio di dispositivi NVMe e FC, inclusi IOPS e latenza<br>Aggiungere driver QXL integrati in VMTools per migliorare la visualizzazione e la risoluzione della console della VM |
| **Gestione dell'inventario** | Estendere la registrazione di storage e VM alla registrazione nello stesso sito |

## Governance

ZSvirt segue un modello leggero di governance open source che definisce manutenzione del progetto, decisioni e collaborazione tra contributori.

[GOVERNANCE.md](GOVERNANCE.md) presenta ruoli, responsabilità dei manutentori, processi decisionali, gestione delle versioni e collaborazione nella comunità.

Con la crescita della comunità, il modello potrà includere manutentori dedicati, gruppi di lavoro e processi più formali.

## Contribuire

Apprezziamo e accogliamo i contributi della comunità. Correzioni, documentazione migliore, proposte di funzionalità, test e condivisione di pratiche di distribuzione, migrazione e gestione contribuiscono a migliorare ZSvirt.

Chi è nuovo può iniziare dalla documentazione, dalle segnalazioni di problemi, dalla verifica dei test, dalle esperienze di migrazione o dalle discussioni. Sono benvenuti anche miglioramenti al codice, agli strumenti e alle integrazioni.

I contributori attivi potranno ricevere riconoscimenti nei ringraziamenti, nelle note di rilascio, negli elenchi dei contributori o in futuri programmi della comunità.

Prima di contribuire, leggi:

- [CONTRIBUTING.md](CONTRIBUTING.md)

## Sicurezza

La procedura per segnalare vulnerabilità è descritta in [SECURITY.md](SECURITY.md).

Non segnalare vulnerabilità attraverso GitHub Issues o Discussions pubbliche.

## Licenza

ZSvirt è distribuito con licenza [GNU General Public License v3.0](LICENSE).

Alcuni repository o componenti possono includere software open source di terze parti con licenze diverse. Consulta `LICENSE`, `NOTICE` e i file correlati in ciascun repository.

## Risorse

<table>
  <tr>
    <td width="50%">
      <h3>🌐 Sito della comunità</h3>
      <p>Scopri funzionalità, casi d’uso, notizie e risorse della comunità ZSvirt.</p>
      <a href="https://zsvirt.io"><strong>Visita il sito →</strong></a>
    </td>
    <td width="50%">
      <h3>▶️ Video</h3>
      <p>Guarda la presentazione di ZSvirt e scopri le sue funzioni principali.</p>
      <a href="https://youtu.be/c6pYmlIoPIU"><strong>Guarda il video del prodotto →</strong></a>
    </td>
  </tr>

  <tr>
    <td width="50%">
      <h3>📝 Blog</h3>
      <p>Leggi novità delle versioni, esperienze di sviluppo e approfondimenti sulla virtualizzazione.</p>
      <a href="https://zsvirt.io/blog"><strong>Leggi il blog →</strong></a>
    </td>
    <td width="50%">
      <h3>💬 GitHub Discussions</h3>
      <p>Fai domande, condividi idee e incontra la comunità ZSvirt.</p>
      <a href="https://github.com/ZSvirt/zsvirt/discussions"><strong>Partecipa alla discussione →</strong></a>
    </td>
  </tr>

  <tr>
    <td width="50%">
      <h3>▶️ YouTube</h3>
      <p>Segui il canale ZSvirt per dimostrazioni, tutorial e aggiornamenti del prodotto.</p>
      <a href="https://youtube.com/@ZSvirt"><strong>Segui su YouTube →</strong></a>
    </td>
    <td width="50%">
      <h3>💼 LinkedIn</h3>
      <p>Segui ZSvirt per notizie sul progetto, iniziative della comunità e approfondimenti del settore.</p>
      <a href="https://www.linkedin.com/in/zsvirt-community/"><strong>Segui su LinkedIn →</strong></a>
    </td>
  </tr>

  <tr>
    <td width="50%">
      <h3>𝕏 X</h3>
      <p>Ricevi gli ultimi annunci e aggiornamenti della comunità ZSvirt.</p>
      <a href="https://x.com/ZSvirt"><strong>Segui su X →</strong></a>
    </td>
    <td width="50%">
      <h3>🎮 Discord</h3>
      <p>Unisciti alla comunità ZSvirt per fare domande, condividere idee e conoscere altri utenti.</p>
      <a href="https://discord.com/invite/KHsw63z9xA"><strong>Unisciti su Discord →</strong></a>
    </td>
  </tr>
</table>
