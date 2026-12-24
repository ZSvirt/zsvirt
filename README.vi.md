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
        alt="ZSvirt Java hằng ngày – Trendshift"
        width="250"
        height="55"
      /></a> <a href="https://trendshift.io/repositories/156451?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-156451"
       target="_blank"
       rel="noopener noreferrer"><img
        src="https://trendshift.io/api/badge/trendshift/repositories/156451/weekly?language=Java"
        alt="ZSvirt Java hằng tuần – Trendshift"
        width="250"
        height="55"
      /></a>&nbsp;&nbsp;
  </p>
  <h1 align="center">
    Ảo hóa mã nguồn mở
    <br>
    Sẵn sàng cho doanh nghiệp, phát triển cùng cộng đồng
  </h1>

  <p align="center">
    <a href="https://zsvirt.io">
      <img
        src="https://img.shields.io/badge/Trang%20web-0F62FE?style=flat-square&logo=googlechrome&logoColor=white"
        alt="Trang web"
      >
    </a>
    <a href="https://zsvirt.io/en/docs">
      <img
        src="https://img.shields.io/badge/T%C3%A0i%20li%E1%BB%87u-7C3AED?style=flat-square&logo=readthedocs&logoColor=white"
        alt="Tài liệu"
      >
    </a>
    <a href="https://demo.zsvirt.io/">
      <img
        src="https://img.shields.io/badge/Demo%20tr%E1%BB%B1c%20tuy%E1%BA%BFn-16A34A?style=flat-square&logo=internetcomputer&logoColor=white"
        alt="Demo trực tuyến"
      >
    </a>
    <a href="https://zsvirt.io/download">
      <img
        src="https://img.shields.io/badge/T%E1%BA%A3i%20xu%E1%BB%91ng-F97316?style=flat-square&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0iI2ZmZiIgZD0iTTUgMjBoMTR2LTJINXYyem0xNC05aC00VjNIOXY4SDVsNyA3IDctN3oiLz48L3N2Zz4%3D"
        alt="Tải xuống"
      >
    </a>
    <a href="https://docs.zsvirt.io/en/docs/user-guide/release-notes/1-2-0">
      <img
        src="https://img.shields.io/badge/Ghi%20ch%C3%BA%20ph%C3%A1t%20h%C3%A0nh-v1.2.0-0D9488?style=flat-square&logo=github&logoColor=white"
        alt="Ghi chú phát hành ZSvirt 1.2.0"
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
    <a href="./README.bs.md">Bosanski</a> |
    <a href="./README.ar.md">العربية</a> |
    <a href="./README.no.md">Norsk</a> |
    <a href="./README.br.md">Português (Brasil)</a> |
    <a href="./README.th.md">ไทย</a> |
    <a href="./README.tr.md">Türkçe</a> |
    <a href="./README.uk.md">Українська</a> |
    <a href="./README.bn.md">বাংলা</a> |
    <a href="./README.gr.md">Ελληνικά</a> |
    <strong>Tiếng Việt</strong>
  </p>
</div>

> **Dùng thử ngay — không cần phần cứng vật lý.** Tải [ảnh qcow2 hoặc OVA](https://zsvirt.io/download), khởi động dưới dạng VM trên VMware, VirtualBox, KVM hoặc máy chủ đám mây (ảo hóa lồng nhau), rồi thiết lập IP. Nút quản lý ZSvirt đã sẵn sàng. Xem [Chạy ZSvirt trong VM](https://zsvirt.io/en/docs/quick-start/nested-virtualization-management-node) hoặc [Bắt đầu nhanh](https://zsvirt.io/en/docs/quick-start).

## ZSvirt là gì?
ZSvirt đưa bộ máy ảo hóa ZSphere của [ZStack](https://www.zstack-cloud.com/), đã được kiểm chứng trong doanh nghiệp, đến với thế giới mã nguồn mở. Với sự hỗ trợ của nhà cung cấp hạ tầng lâu năm [ZStack](https://www.zstack-cloud.com/), ZSvirt là nền tảng gọn nhẹ, có khả năng mở rộng để chạy và quản lý máy ảo mà không bị ràng buộc với nhà cung cấp.

Cài đặt nút quản lý, kết nối các máy chủ KVM và quản lý VM, cụm, lưu trữ, mạng qua giao diện web, RESTful API (cùng Terraform và SDK Go/Python/Java) hoặc CLI. Công cụ di chuyển VMware được tích hợp sẵn: di chuyển trực tuyến, nhập OVF và tải lên VMDK.

## 🗣️ Hướng dẫn phát âm

Chúng tôi đã nghe cộng đồng phát âm ZSvirt theo vài cách khác nhau, và không cách nào là sai. Gợi ý của chúng tôi: hòa **Z** và **S** thành một âm duy nhất, để tên đọc lên thành **"Z-s Virt"** — gần với "zeese Virt" (zi-zơ Vớt).

Đây cũng là nơi tinh thần vui tươi của cái tên này sống: đọc như một âm, nó nói **"This is Virtualization"**, chính là ý tưởng cốt lõi của dự án. Nếu bạn thích đọc từng chữ cái là **"Z-S-virt,"** thì cũng hoàn toàn ổn. Hãy đọc theo cách tự nhiên nhất với bạn.

## Khám phá sản phẩm

<details open>
  <summary>
    <strong>📊 BẢNG ĐIỀU KHIỂN — Tổng quan vận hành thống nhất</strong>
  </summary>

  <br>

  <p align="center">
    <a href="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-dashboard.png">
      <img
        src="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-dashboard.png"
        alt="Bảng điều khiển vận hành ZSvirt"
        width="100%"
      >
    </a>
  </p>
</details>

<br>

<details>
  <summary>
    <strong>🗂️ DANH MỤC — Quản lý hạ tầng tập trung</strong>
  </summary>

  <br>

  <p align="center">
    <a href="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-inventory.png">
      <img
        src="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-inventory.png"
        alt="Danh mục hạ tầng ZSvirt"
        width="100%"
      >
    </a>
  </p>
</details>

<br>

<details>
  <summary>
    <strong>🔄 QUẢN LÝ DI CHUYỂN — Di chuyển khối lượng công việc</strong>
  </summary>

  <br>

  <p align="center">
    <a href="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-migration-management.png">
      <img
        src="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-migration-management.png"
        alt="Quản lý di chuyển ZSvirt"
        width="100%"
      >
    </a>
  </p>
</details>

## Demo trực tuyến

[Demo ZSvirt](https://demo.zsvirt.io/) là môi trường được lưu trữ miễn phí để dùng thử ZSvirt trực tuyến, không cần cài đặt hay đăng ký. Mở liên kết và nhấn **Demo Login** để khám phá nền tảng.

## Kiến trúc

ZSvirt có kiến trúc mô-đun xoay quanh quản lý tài nguyên ảo hóa, lớp quản lý, dịch vụ mở rộng và công cụ vận hành.

Các năng lực cốt lõi gồm:

- **Ảo hóa điện toán**: quản lý máy chủ, cụm, máy ảo, ảnh và vòng đời.
- **Ảo hóa mạng**: mạng ảo, dịch vụ mạng, nhóm bảo mật và các chức năng liên quan.
- **Ảo hóa lưu trữ**: lưu trữ chính, lưu trữ sao lưu, ổ đĩa, bản chụp nhanh và quản lý tài nguyên lưu trữ.
- **Lớp quản lý**: khung API, mô hình phân quyền, sự kiện, cảnh báo, kiểm toán và vận hành hệ thống.
- **Dịch vụ mở rộng**: di chuyển, khôi phục thảm họa, giám sát, hạn ngạch, kiểm soát truy cập và vận hành doanh nghiệp.
- **Công cụ và tích hợp**: cài đặt, chẩn đoán, di chuyển, tập lệnh tự động hóa, agent, CLI và tích hợp hệ thống bên ngoài.

Kiến trúc phần mềm chú trọng tính bất đồng bộ, không trạng thái, khả năng mở rộng và tự động hóa:

- **Kiến trúc bất đồng bộ**: thông điệp, phương thức và lời gọi HTTP bất đồng bộ giúp giảm chặn và tăng thông lượng hệ thống.
- **Dịch vụ không trạng thái**: mỗi yêu cầu không phụ thuộc vào trạng thái của yêu cầu khác, giúp dễ mở rộng, khôi phục và vận hành.
- **Mở rộng bằng plugin**: mở rộng theo chiều ngang các loại tài nguyên, chức năng nghiệp vụ và khả năng tích hợp thông qua plugin.
- **Bộ máy luồng công việc**: quản lý thứ tự thao tác phức tạp, hỗ trợ hoàn tác và khôi phục khi có lỗi.
- **Thẻ và truy vấn**: mở rộng thuộc tính, phân loại tài nguyên, truy vấn thống nhất và điều phối tự động hóa.
- **Triển khai tự động**: công cụ tự động hóa xử lý triển khai, cấu hình và vận hành, giảm độ phức tạp của triển khai và bảo trì.

<p align="center">
  <img
    src="./assets/zsvirt-architecture.svg"
    alt="Kiến trúc ZSvirt"
    width="100%"
  >
</p>

## Hướng dẫn di chuyển từ VMware

Khi doanh nghiệp đánh giá lại chiến lược ảo hóa, di chuyển từ VMware sang nền tảng khác trở thành vấn đề quan trọng để kiểm soát chi phí, tăng tính linh hoạt của hạ tầng và duy trì vận hành ổn định lâu dài.

ZSvirt cung cấp chức năng di chuyển và công cụ vận hành để đánh giá, lập kế hoạch và chuyển khối lượng công việc từ môi trường VMware hiện có sang hạ tầng ảo hóa dựa trên ZSvirt.

- [Hướng dẫn di chuyển từ VMware](https://zsvirt.io/vmware-alternative/)

<p align="center">
  <a href="https://zsvirt.io/vmware-alternative/">
    <img
      src="https://github.com/ZSvirt/.github/blob/main/assets/zvirt-migrate.png?raw=true"
      alt="Di chuyển từ VMware sang ZSvirt"
      width="100%"
    >
  </a>
</p>

## Bắt đầu nhanh

Cách nhanh nhất để đánh giá ZSvirt là làm theo hướng dẫn bắt đầu nhanh trong tài liệu. Hướng dẫn trình bày cách chuẩn bị tài nguyên điện toán, mạng và lưu trữ, khởi tạo dịch vụ quản lý và tạo máy ảo đầu tiên.

Muốn thử trong VM trước? Tải [ảnh qcow2 hoặc OVA](https://zsvirt.io/download) và chạy nút quản lý trong trình giám sát máy ảo — xem [Chạy ZSvirt trong VM](https://zsvirt.io/en/docs/quick-start/nested-virtualization-management-node).

🚀 [Bắt đầu nhanh](https://zsvirt.io/en/docs/quick-start)<br>
▶️ [Video](https://youtu.be/LsSJlBRUvYw)

## Thực tiễn tốt
ZSvirt sử dụng cùng bộ máy doanh nghiệp với ZSphere và kế thừa những thành công đã được kiểm chứng ở các khách hàng toàn cầu dưới đây.
<p align="center">
  <img
    src="https://github.com/ZSvirt/.github/blob/main/assets/zsvirt-partner-en.png?raw=true"
    alt="Khách hàng và đối tác ZSvirt toàn cầu"
    width="100%"
  >
</p>

## So sánh nền tảng ảo hóa

So sánh Proxmox VE, VMware vSphere và ZSvirt

<p align="center">
  <img
    src="https://raw.githubusercontent.com/ZSvirt/.github/main/assets/zsvirt-comparison.png"
    alt="So sánh Proxmox VE và ZSvirt"
    width="100%"
  >
</p>

## Lộ trình

#### Nửa cuối năm 2026

| Lĩnh vực | Công việc dự kiến |
|---|---|
| **Bảo mật** | Bổ sung mã hóa đĩa của VM<br>Bổ sung mã hóa quá trình di chuyển VM |
| **DRS và di chuyển VM** | Bổ sung các tùy chọn di chuyển linh hoạt hơn:<br>• Có thể di chuyển từng đĩa riêng lẻ<br>• Hỗ trợ cả di chuyển nóng và lạnh cho kịch bản SAN sang SAN |
| **ZMigrate** | **ZMigrate 2.1**:<br>• Bổ sung bước kiểm tra trước để giảm rủi ro cho các đợt di chuyển phức tạp<br>• Quy trình di chuyển đơn giản và thông minh hơn |
| **Vận hành** | Bổ sung các chỉ số thời gian CPU Ready của VM, độ trễ đọc/ghi đĩa của VM, tỷ lệ mất gói mạng và thời gian CPU Ready của máy chủ<br>Hỗ trợ mức log chi tiết hơn khi chuyển tiếp tới syslog bên ngoài<br>Bổ sung giám sát thiết bị NVMe và FC, bao gồm IOPS và độ trễ<br>Bổ sung trình điều khiển QXL tích hợp trong VMTools để cải thiện hiển thị và độ phân giải của bảng điều khiển VM |
| **Quản lý tài nguyên** | Mở rộng khả năng đăng ký lưu trữ và VM để bao gồm đăng ký trong cùng một site |

## Quản trị dự án

ZSvirt áp dụng mô hình quản trị mã nguồn mở gọn nhẹ, xác định cách bảo trì dự án, ra quyết định và cộng tác giữa những người đóng góp.

[GOVERNANCE.md](GOVERNANCE.md) giới thiệu vai trò trong dự án, trách nhiệm của người bảo trì, quy trình ra quyết định, quản lý phiên bản và cộng tác cộng đồng.

Khi cộng đồng phát triển, mô hình có thể bổ sung người bảo trì chuyên trách, nhóm công tác và quy trình chính thức hơn.

## Đóng góp

Chúng tôi chào đón và trân trọng đóng góp của cộng đồng. Sửa lỗi, cải thiện tài liệu, đề xuất tính năng, thêm kiểm thử hoặc chia sẻ kinh nghiệm triển khai, di chuyển và vận hành đều giúp ZSvirt tốt hơn.

Người mới có thể bắt đầu với tài liệu, báo cáo vấn đề, xác minh kiểm thử, kinh nghiệm di chuyển hoặc thảo luận. Các nhà phát triển cũng được chào đón để cải thiện mã, công cụ và tích hợp.

Người đóng góp tích cực có thể được ghi nhận qua lời cảm ơn của cộng đồng, ghi chú phát hành, danh sách đóng góp hoặc các chương trình cộng đồng trong tương lai.

Trước khi đóng góp, hãy đọc:

- [CONTRIBUTING.md](CONTRIBUTING.md)

## Bảo mật

Quy trình báo cáo lỗ hổng được mô tả trong [SECURITY.md](SECURITY.md).

Không báo cáo lỗ hổng bảo mật qua GitHub Issues hoặc Discussions công khai.

## Giấy phép

ZSvirt được cấp phép theo [GNU General Public License v3.0](LICENSE).

Một số kho mã hoặc thành phần có thể chứa phần mềm mã nguồn mở của bên thứ ba theo giấy phép khác. Xem `LICENSE`, `NOTICE` và các tệp liên quan trong từng kho mã để biết chi tiết.

## Tài nguyên

<table>
  <tr>
    <td width="50%">
      <h3>🌐 Trang web cộng đồng</h3>
      <p>Khám phá tính năng, trường hợp sử dụng, tin tức và tài nguyên cộng đồng ZSvirt.</p>
      <a href="https://zsvirt.io"><strong>Truy cập trang web →</strong></a>
    </td>
    <td width="50%">
      <h3>▶️ Video</h3>
      <p>Xem giới thiệu sản phẩm ZSvirt và tìm hiểu các năng lực cốt lõi.</p>
      <a href="https://youtu.be/c6pYmlIoPIU"><strong>Xem video sản phẩm →</strong></a>
    </td>
  </tr>

  <tr>
    <td width="50%">
      <h3>📝 Blog</h3>
      <p>Đọc cập nhật phiên bản, câu chuyện kỹ thuật và kiến thức về ảo hóa.</p>
      <a href="https://zsvirt.io/blog"><strong>Đọc blog →</strong></a>
    </td>
    <td width="50%">
      <h3>💬 GitHub Discussions</h3>
      <p>Đặt câu hỏi, chia sẻ ý tưởng và kết nối với cộng đồng ZSvirt.</p>
      <a href="https://github.com/ZSvirt/zsvirt/discussions"><strong>Tham gia thảo luận →</strong></a>
    </td>
  </tr>

  <tr>
    <td width="50%">
      <h3>▶️ YouTube</h3>
      <p>Theo dõi kênh ZSvirt để xem trình diễn, hướng dẫn và cập nhật sản phẩm.</p>
      <a href="https://youtube.com/@ZSvirt"><strong>Theo dõi trên YouTube →</strong></a>
    </td>
    <td width="50%">
      <h3>💼 LinkedIn</h3>
      <p>Theo dõi tin dự án, hoạt động nổi bật của cộng đồng và thông tin ngành.</p>
      <a href="https://www.linkedin.com/in/zsvirt-community/"><strong>Theo dõi trên LinkedIn →</strong></a>
    </td>
  </tr>

  <tr>
    <td width="50%">
      <h3>𝕏 X</h3>
      <p>Nhận thông báo mới nhất của ZSvirt và cập nhật cộng đồng.</p>
      <a href="https://x.com/ZSvirt"><strong>Theo dõi trên X →</strong></a>
    </td>
    <td width="50%">
      <h3>🎮 Discord</h3>
      <p>Tham gia cộng đồng ZSvirt để đặt câu hỏi, chia sẻ ý tưởng và kết nối với người dùng khác.</p>
      <a href="https://discord.com/invite/KHsw63z9xA"><strong>Tham gia Discord →</strong></a>
    </td>
  </tr>
</table>
