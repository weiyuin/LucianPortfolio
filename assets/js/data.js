/* ==========================================================================
   DỮ LIỆU CỦA WEBSITE — chỉ cần sửa file này để cập nhật nội dung.
   Không cần sửa HTML khi thêm tài liệu, danh mục, phần mềm hay liên kết.

   Lưu ý khi sửa:
   - Chuỗi đặt trong dấu ngoặc kép "..."; mỗi mục cách nhau bằng dấu phẩy.
   - Trường nào chưa có thông tin thì để chuỗi rỗng "" (website tự ẩn
     hoặc ghi "Chưa cập nhật" / "Chưa cấu hình").
   - Lưu file ở bảng mã UTF-8 để giữ đúng tiếng Việt và tiếng Trung.
   ========================================================================== */

window.SITE_DATA = {

  /* ---------- 1. Thông tin cá nhân ---------- */
  profile: {
    name: "Lucian",
    role: "Machine Vision – Software Engineer",
    // Giới thiệu ở trang Kết nối — tối đa hai câu.
    intro: "Mình là Lucian, Machine Vision – Software Engineer. Trang này lưu tài liệu Machine Vision, IT, lập trình và học tiếng Anh, tiếng Trung của mình."
  },

  /* ---------- 2. Hai nút hướng dẫn phần mềm Vision ----------
     Điền URL đầy đủ (bắt đầu bằng https://). Để "" thì nút hiện "Chưa cấu hình". */
  visionGuides: [
    { id: "vision-vi", label: "Vision · Tiếng Việt", lang: "vi", url: "https://weiyuin.github.io/Website-for-Vision-usage-instructions/" },
    { id: "vision-zh", label: "Vision · 中文", lang: "zh-Hans", url: "https://weiyuin.github.io/Luster-MachineVision/" }
  ],

  /* ---------- 3. Thư mục gốc của tài liệu ----------
     Đường dẫn tính từ thư mục chứa index.html, KHÔNG có dấu / ở đầu.
     Đổi nơi lưu tài liệu thì chỉ sửa ở đây, ví dụ: code: "docs/code".
     Mỗi tài liệu dùng thư mục gốc trùng với "type" của nó
     (hoặc theo trường "root" nếu tài liệu có khai báo riêng). */
  assetRoots: {
    code: "assets/docs/code",
    pdf: "doc/pdf"
  },

  /* ---------- 4. Loại tài liệu ----------
     view: "code" → có khung xem code ngay trên trang.
     view: "file" → có nút mở trong tab mới và nút tải về. */
  documentTypes: {
    code: { label: "Code", view: "code" },
    pdf: { label: "PDF", view: "file", openLabel: "Mở PDF" }
  },

  /* ---------- 5. Danh mục (nhiều cấp) ----------
     id: mã duy nhất, không dấu, không đổi sau khi đã dùng.
     title: tên hiển thị, đổi tự do.
     children: danh mục con, lồng bao nhiêu cấp cũng được. */
  categories: [
    {
      id: "code",
      title: "Code",
      children: [
        { id: "code-learning", title: "Code_Learning" },
        { id: "code-h510", title: "H510脚本" },
        { id: "code-h820-m03", title: "H820-M03" },
        { id: "code-math", title: "Math" },
        { id: "code-vision-assembly", title: "VisionAssembly" },
        { id: "code-jiaozhen", title: "校针" },
        { id: "code-jilu", title: "记录" }
      ]
    },
    { id: "vision-theory", title: "Lý thuyết Vision" },
    { id: "it", title: "IT & Lập trình" },
    {
      id: "languages",
      title: "Học tiếng",
      children: [
        { id: "lang-english", title: "Tiếng Anh" },
        { id: "lang-chinese", title: "Tiếng Trung" }
      ]
    }
  ],

  /* ---------- 6. Tài liệu ----------
     id          mã duy nhất, ổn định.
     title       tên hiển thị, KHÔNG cần giống tên file.
     type        khóa trong documentTypes ("code" hoặc "pdf").
     categoryId  id của danh mục chứa tài liệu.
     path        đường dẫn file thật, tính từ thư mục gốc của loại tài liệu.
                 Viết đúng tên thật của file (giữ khoảng trắng, tiếng Việt,
                 tiếng Trung); không cần tự đổi sang dạng %20, %E5...
     language    ngôn ngữ lập trình (chỉ cho code): python, csharp, cpp,
                 javascript, html, json, ini, markdown, text...
     tags        từ khóa phục vụ tìm kiếm.
     description mô tả ngắn, có thể để "".
     Tùy chọn:
     root        dùng thư mục gốc khác (khóa trong assetRoots).
     encoding    ép bảng mã khi file không phải UTF-8, ví dụ "gb18030".

     CÁC MỤC DƯỚI ĐÂY LÀ FILE MẪU để kiểm tra chức năng — xóa hoặc thay
     bằng tài liệu thật của bạn. */
  
  
  documents: [
    // Python VisionAssembly Library
    {
      id: "GvGluePathAOI",
      title: "Thư viện kiểm tra đường keo GvGluePathAOI",
      type: "code",
      categoryId: "code-vision-assembly",
      path: "VisionAssembly/GvGluePathAOI.py",
      language: "python",
      tags: ["python", "VisionAssembly"],
      description: "Thư viện kiểm tra đường keo GvGluePathAOI, dùng trong dự án Machine Vision."
    },
    {
      id: "ScImageShow",
      title: "Thư viện hiển thị ảnh ScImageShow",
      type: "code",
      categoryId: "code-vision-assembly",
      path: "VisionAssembly/ScImageShow.py",
      language: "python",
      tags: ["python", "VisionAssembly"],
      description: "Thư viện hiển thị ảnh ScImageShow, dùng trong dự án Machine Vision."
    },
    {
      id: "ScFile",
      title: "Thư viện đọc ghi file ScFile",
      type: "code",
      categoryId: "code-vision-assembly",
      path: "VisionAssembly/ScFile.py",
      language: "python",
      tags: ["python", "VisionAssembly"],
      description: "Thư viện đọc ghi file ScFile, dùng trong dự án Machine Vision."
    },
    {
      id: "ScMsgReport",
      title: "Thư viện ScMsgReport",
      type: "code",
      categoryId: "code-vision-assembly",
      path: "VisionAssembly/ScMsgReport.py",
      language: "python",
      tags: ["python", "VisionAssembly"],
      description: "Thư viện ScMsgReport, dùng trong dự án Machine Vision."
    },
    {
      id: "ScShape",
      title: "Thư viện ScShape",
      type: "code",
      categoryId: "code-vision-assembly",
      path: "VisionAssembly/ScShape.py",
      language: "python",
      tags: ["python", "VisionAssembly"],
      description: "Thư viện ScShape, dùng trong dự án Machine Vision."
    },
    {
      id: "mau-file-dai",
      title: "Mẫu: File rất dài và có dòng rất dài",
      type: "code",
      categoryId: "code-vision-assembly",
      path: "VisionAssembly/mau_file_dai.py",
      language: "python",
      tags: ["mẫu", "VisionAssembly", "cuộn"],
      description: "Dùng để thử cuộn dọc và cuộn ngang bên trong khung code."
    },
    {
      id: "mau-ghi-chu-debug",
      title: "Mẫu: Ghi chú debug",
      type: "code",
      categoryId: "code-jilu",
      path: "记录/调试记录_mau.md",
      language: "markdown",
      tags: ["mẫu", "记录", "ghi chú"],
      description: ""
    },
    // H510脚本
    {
      id: "H510-ROI",
      title: "H510-ROI-分割生成",
      type: "code",
      categoryId: "code-h510",
      path: "H510脚本/分割ROI生成_054.py",
      language: "python",
      tags: ["H510", "脚本"],
      description: "H510脚本 分割ROI生成"
    },
    {
      id: "H510-ROI-排线",
      title: "H510-ROI-排线_562",
      type: "code",
      categoryId: "code-h510",
      path: "H510脚本/分割ROI生成_排线_562.py",
      language: "python",
      tags: ["H510", "脚本"],
      description: "H510脚本 分割ROI生成_排线"
    },
    {
      id: "胶路计算_272",
      title: "胶路计算_272",
      type: "code",
      categoryId: "code-h510",
      path: "H510脚本/胶路计算_272.py",
      language: "python",
      tags: ["H510", "脚本"],
      description: "H510脚本 胶路计算_272"
    },
    {
      id: "胶重判断",
      title: "胶重判断",
      type: "code",
      categoryId: "code-h510",
      path: "H510脚本/胶重判断.py",
      language: "python",
      tags: ["H510", "脚本"],
      description: "H510脚本 胶重判断"
    },
    {
      id: "标定_脚本123",
      title: "标定_脚本123",
      type: "code",
      categoryId: "code-h510",
      path: "H510脚本/标定_脚本123.py",
      language: "python",
      tags: ["H510", "脚本"],
      description: "H510脚本 标定_脚本123"
    },
    //Code_Learning
    {
      id: "align_LEVEL5",
      title: "alignLEVEL5",
      type: "code",
      categoryId: "code-learning",
      path: "Code_Learning/align_LEVEL5.py",
      language: "python",
      tags: ["Python", "学习"],
      description: "Hàm alignLEVEL5 dùng để hiệu chỉnh vị trí của một hình ảnh (image) dựa trên các điểm đặc trưng (feature points) và các tham số hiệu chỉnh (alignment parameters)."
    },
    {
      id: "duiwei_lv5",
      title: "duiwei_lv5",
      type: "code",
      categoryId: "code-learning",
      path: "Code_Learning/duiwei_lv5.py",
      language: "python",
      tags: ["Python", "学习"],
      description: "对位Level5函数，用于根据特征点和对位参数调整图像的位置。"
    },
    {
      id: "noisuytuyentinh",
      title: "Nội suy tuyến tính",
      type: "code",
      categoryId: "code-learning",
      path: "Code_Learning/noi_suy_tuyen_tinh.py",
      language: "python",
      tags: ["Python", "学习"],
      description: "Tạo tập hợp các điểm nội suy tuyến tính cách đều nhau giữa hai điểm đầu và cuối nằm từ trung điểm trên một đường thẳng."
    },
    {
      id: "cung_tron_nho",
      title: "Cung tròn nhỏ",
      type: "code",
      categoryId: "code-learning",
      path: "Code_Learning/cung_tron_nho.py",
      language: "python",
      tags: ["Python", "学习"],
      description: "Tạo tập hợp điểm trên một cung tròn nhỏ dựa trên bán kính, góc bắt đầu và góc kết thúc."
    },
    {
      id: "Blob2LineSeg",
      title: "Blob2LineSeg",
      type: "code",
      categoryId: "code-learning",
      path: "Code_Learning/Blob2LineSeg.py",
      language: "python",
      tags: ["Python", "学习"],
      description: "Tính khoảng cách ngắn nhất và dài nhất từ một blob đến một đoạn thẳng."
    },
    {
      id: "Calibration_9_Steps",
      title: "Calibration_9_Steps",
      type: "code",
      categoryId: "code-learning",
      path: "Code_Learning/标定显示.py",
      language: "python",
      tags: ["Python", "学习"],
      description: "Hiển thị kết quả 9 bước hiệu chuẩn (Calibration 9 Steps) trong dự án Machine Vision."
    },
    {
      id: "Relate Calibration_9_Steps",
      title: "Relate Calibration_9_Steps",
      type: "code",
      categoryId: "code-learning",
      path: "Code_Learning/关联显示.py",
      language: "python",
      tags: ["Python", "学习"],
      description: "Hiển thị kết quả hiệu chuẩn liên kết trong dự án Machine Vision."
    },
    {
      id: "code-luong-giac",
      title: "Code liên quan đến lượng giác",
      type: "code",
      categoryId: "code-learning",
      path: "Code_Learning/code.py",
      language: "python",
      tags: ["Python", "学习"],
      description: "Các hàm lượng giác."
    },
    {
      id: "code-anh-xa",
      title: "Code ánh xạ 1 điểm qua 1 đường thẳng phản xạ (đối xứng trục) với phương ngang 1 góc alpha.",
      type: "code",
      categoryId: "code-learning",
      path: "Code_Learning/code_anh_xa.py",
      language: "python",
      tags: ["Python", "学习"],
      description: "Code ánh xạ 1 điểm qua 1 đường thẳng phản xạ (đối xứng trục) với phương ngang 1 góc alpha."
    },
    {
      id: "code-tao-duong-tron",
      title: "Tạo đường tròn ngoại tiếp 3 điểm",
      type: "code",
      categoryId: "code-learning",
      path: "Code_Learning/duong_tron_ngoai_tuyen.py",
      language: "python",
      tags: ["Python", "学习"],
      description: "Code tìm tâm và bán kính đường tròn ngoại tiếp 3 điểm A,B,C cho trước."
    },
    //校针
    {
      id: "校针计算偏差",
      title: "校针计算偏差",
      type: "code",
      categoryId: "code-jiaozhen",
      path: "校针/校针计算偏差.py",
      language: "python",
      tags: ["Python", "校针"],
      description: "Tính toán độ lệch của 校针."
    },
    {
      id: "校针记录",
      title: "校针记录",
      type: "code",
      categoryId: "code-jiaozhen",
      path: "校针/校针记录.py",
      language: "python",
      tags: ["Python", "校针"],
      description: "Ghi lại dữ liệu 校针."
    },

    //记录
    {
      id: "csv记录",
      title: "csv记录",
      type: "code",
      categoryId: "code-jilu",
      path: "记录/csv记录.py",
      language: "python",
      tags: ["Python", "记录"],
      description: "Ghi lại dữ liệu vào file CSV."
    },
    {
      id: "LOG发送",
      title: "LOG发送",
      type: "code",
      categoryId: "code-jilu",
      path: "记录/LOG发送.py",
      language: "python",
      tags: ["Python", "记录"],
      description: "Ghi lại dữ liệu 发送 vào file txt."
    },
    {
      id: "LOG接收",
      title: "LOG接收",
      type: "code",
      categoryId: "code-jilu",
      path: "记录/LOG接收.py",
      language: "python",
      tags: ["Python", "记录"],
      description: "Ghi lại dữ liệu 接收 vào file txt."
    },
    {
      id: "导图指令",
      title: "导图指令",
      type: "code",
      categoryId: "code-jilu",
      path: "记录/导图指令.py",
      language: "python",
      tags: ["Python", "记录"],
      description: "Code 导图指令."
    },
    //PDF
    {
      id: "Python-Level0-Middle",
      title: "Python thực chiến từ Level 0 đến Middle",
      type: "pdf",
      categoryId: "it",
      path: "IT/Python_Thuc_Chien_Level_0_den_Middle_High.pdf",
      tags: ["IT", "Python", "lý thuyết"],
      description: "Hướng dẫn thực chiến Python từ cơ bản đến trung cấp."
    },
    {
      id: "Python-Level0",
      title: "Tài liệu Python Level 0",
      type: "pdf",
      categoryId: "it",
      path: "IT/PythonLevel0.pdf",
      tags: ["Python", "IT", "lập trình"],
      description: ""
    },
    {
      id: "CSharp-Level0-Middle",
      title: "C# thực chiến từ Level 0 đến Middle",
      type: "pdf",
      categoryId: "it",
      path: "IT/CSharp_PhongVan_Zero_Middle_WinForms.pdf",
      tags: ["C#", "IT", "lập trình"],
      description: ""
    },
    {
      id: "tieng-trung",
      title: "Tiếng Trung công việc - Machine Vision",
      type: "pdf",
      categoryId: "lang-chinese",
      path: "hoctieng/tieng-trung-cong-viec-fae-machine-vision-hsk5.pdf",
      tags: ["mẫu", "tiếng Trung", "中文"],
      description: "Tài liệu học tiếng Trung công việc, chuyên ngành Machine Vision, trình độ HSK5."
    },
    {
      id: "tieng-anh",
      title: "Tiếng Anh công việc - Machine Vision A2-B2",
      type: "pdf",
      categoryId: "lang-english",
      path: "hoctieng/English_for_FAE_Machine_Vision_A2_to_B1_B2.pdf",
      tags: ["mẫu", "tiếng Anh", "English"],
      description: "Tài liệu học tiếng Anh công việc, chuyên ngành Machine Vision, trình độ A2-B2."
    }
  ],

  /* ---------- 7. Phần mềm tự phát triển ----------
     name, description: nên có. driveUrl: link Google Drive đầy đủ.
     version, os, updated: chỉ điền khi có; để "" thì không hiển thị.
     Mục dưới đây là MẪU — sửa lại hoặc xóa. Ví dụ một mục đầy đủ:
     {
       id: "ten-phan-mem",
       name: "Tên phần mềm",
       description: "Phần mềm dùng để làm gì.",
       version: "1.0.0",
       os: "Windows 10/11",
       updated: "2026-11-16",
       driveUrl: "https://drive.google.com/..."
     } */
  software: [
    {
      id: "phan-mem-lucian",
      name: "Phần mềm LUCIAN",
      description: "Phân mềm truyền, nhận thông tin giữa server và client, tạo file Calibration 9 steps dùng trong các dự án Machine Vision.",
      version: "1.0.0",
      os: "",
      updated: "16/11/2026",
      driveUrl: "https://drive.google.com/file/d/1rU5vVySZKCFi-18LdzeBBHEzUMGbNO8u/view"
    },
    {
      id: "phan-mem-lucianv2",
      name: "Phần mềm LUCIAN",
      description: "Phân mềm truyền, nhận thông tin giữa server và client, tạo file Calibration 9 steps dùng trong các dự án Machine Vision.",
      version: "1.0.1",
      os: "",
      updated: "21/11/2026",
      driveUrl: "https://drive.google.com/file/d/1PJnWrG0XNGNG5yFNVTrs_wU1TYNIVq-q/view?usp=sharing"
    }
  ],

  /* ---------- 8. Nền tảng kết nối ----------
     url     link đầy đủ (https://...) — có thì hiện nút mở trong tab mới.
     handle  tên tài khoản / ID — nếu không có url sẽ có nút "Sao chép".
     qr      đường dẫn ảnh QR, ví dụ "assets/img/qr/wechat.png".
     Website không tự suy ra URL từ tên tài khoản. */
  platforms: [
    { id: "github", name: "GitHub", url: "https://github.com/weiyuin", handle: "", qr: "" },
    { id: "leetcode", name: "LeetCode", url: "https://leetcode.com/u/weiyuin/", handle: "", qr: "" },
    { id: "facebook", name: "Facebook", url: "https://www.facebook.com/WeiYuin.VN", handle: "", qr: "" },
    { id: "instagram", name: "Instagram", url: "https://www.instagram.com/_.weiyuin/", handle: "", qr: "" },
    { id: "threads", name: "Threads", url: "https://www.threads.com/@_.weiyuin", handle: "", qr: "" },
    { id: "wechat", name: "WeChat", url: "https://wechat.com/weiyuin", handle: "", qr: "" },
    { id: "zalo", name: "Zalo", url: "https://zalo.com/weiyuin", handle: "", qr: "" }
  ],

  /* ---------- 9. Tùy chọn ---------- */
  settings: {
    // true: ẩn nền tảng chưa có thông tin; false: hiện "Chưa cập nhật".
    hideEmptyPlatforms: false
  }
};
