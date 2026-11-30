from django.shortcuts import render
from django.http import Http404


# ==========================================================
# GENERAL PAGES
# ==========================================================

def home(request):
    return render(request, "core/home.html")


def library(request):
    return render(request, "core/library.html", {
        "books": BOOKS
    })


# ==========================================================
# MINDGUIDE
# ==========================================================

def guide(request):
    return render(request, "core/guide.html")


# ==========================================================
# MINDGUIDE DETAILS
# ==========================================================

def guide_social(request):
    return render(request, "core/guide_social.html")


def guide_psychoanalysis(request):
    return render(request, "core/guide_psychoanalysis.html")


def guide_cognitive(request):
    return render(request, "core/guide_cognitive.html")


def guide_gestalt(request):
    return render(request, "core/guide_gestalt.html")


def guide_brain(request):
    return render(request, "core/guide_brain.html")


def guide_emotion(request):
    return render(request, "core/guide_emotion.html")


def guide_dreams(request):
    return render(request, "core/guide_dreams.html")


def guide_mental_health(request):
    return render(request, "core/guide_mental_health.html")


def guide_humanistic(request):
    return render(request, "core/guide_humanistic.html")


def guide_development(request):
    return render(request, "core/guide_development.html")


# ==========================================================
# OLD MINDGUIDE PAGES
# ==========================================================

def guide_detail(request):
    return render(request, "core/guide_detail.html")


def stress_detail(request):
    return render(request, "core/stress_detail.html")


def self_detail(request):
    return render(request, "core/self_detail.html")


def relationships_detail(request):
    return render(request, "core/relationships_detail.html")


def sleep_detail(request):
    return render(request, "core/sleep_detail.html")


def help_detail(request):
    return render(request, "core/help_detail.html")


# ==========================================================
# MINDLIBRARY
# LITERATURE + PSYCHOLOGY
# TOTAL: 18 BOOKS
# ==========================================================

BOOKS = {

    # ------------------------------------------------------
    # 01. NGƯỜI ĐUA DIỀU
    # ------------------------------------------------------

    "nguoi-dua-dieu": {
        "title": "Người đua diều",
        "author": "Khaled Hosseini",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/nguoi-dua-dieu.jpg",

        "intro": (
            "Người đua diều là câu chuyện về tình bạn, tình thân, "
            "tội lỗi, sự phản bội và hành trình tìm kiếm sự tha thứ. "
            "Tác phẩm đặt nhân vật trước những lựa chọn khó khăn "
            "và cho thấy những ám ảnh của quá khứ có thể ảnh hưởng "
            "đến con người như thế nào."
        ),

        "author_words": (
            "Khaled Hosseini thường viết về những con người bị cuốn "
            "vào biến động của lịch sử nhưng vẫn cố gắng giữ lại "
            "tình yêu thương, lòng trung thành và hy vọng."
        ),

        "themes": [
            "Tình bạn",
            "Gia đình",
            "Tội lỗi và sự tha thứ",
            "Ký ức",
            "Trưởng thành"
        ],

        "reading_link":
            "https://dilib.vn/img/pdf/14467-nguoi-dua-dieu-thuviensach.vn.pdf"
    },


    # ------------------------------------------------------
    # 02. NGÀN MẶT TRỜI RỰC RỠ
    # ------------------------------------------------------

    "ngan-mat-troi-ruc-ro": {
        "title": "Ngàn mặt trời rực rỡ",
        "author": "Khaled Hosseini",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/ngan-mat-troi-ruc-ro.jpg",

        "intro": (
            "Tác phẩm kể về cuộc đời của hai người phụ nữ Afghanistan "
            "trong bối cảnh chiến tranh và biến động xã hội. "
            "Qua những mất mát, đau khổ và thử thách, tác phẩm "
            "làm nổi bật sức mạnh của tình thân, sự hy sinh "
            "và khả năng con người tìm thấy hy vọng trong nghịch cảnh."
        ),

        "author_words": (
            "Khaled Hosseini thường khai thác những câu chuyện cá nhân "
            "để phản ánh số phận con người giữa những biến động lớn "
            "của xã hội và lịch sử."
        ),

        "themes": [
            "Tình thân",
            "Chiến tranh",
            "Hy sinh",
            "Nghị lực",
            "Hy vọng"
        ],

        "reading_link":
            "https://medialib.qlgd.edu.vn/Uploads/THU_VIEN/shn/2/927/UserFiles/Ngan-Mat-Troi-Ruc-Ro---Khaled-Hosseini-e8d5514a-b208-4c76-b091-6fb270744b76.pdf"
    },


    # ------------------------------------------------------
    # 03. BẢN CHẤT CỦA NGƯỜI
    # ------------------------------------------------------

    "ban-chat-cua-nguoi": {
        "title": "Bản chất của người",
        "author": "Han Kang",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/ban-chat-cua-nguoi.jpg",

        "intro": (
            "Bản chất của người là tác phẩm của nhà văn Han Kang, "
            "được Kim Ngân dịch. Cuốn sách mở ra những suy ngẫm về "
            "con người, bản chất của sự tồn tại, ký ức và những khía cạnh "
            "phức tạp trong đời sống tinh thần."
        ),

        "author_words": (
            "Han Kang là nhà văn Hàn Quốc, nổi bật với lối viết giàu "
            "chiều sâu, thường khai thác những vấn đề về con người, "
            "ký ức, thân phận và những biến động trong đời sống."
        ),

        "themes": [
            "Bản chất con người",
            "Tâm lý",
            "Ký ức",
            "Sự tồn tại",
            "Nội tâm"
        ],

        "reading_link":
            "https://www.scribd.com/document/780080972/B%E1%BA%A3n-Ch%E1%BA%A5t-C%E1%BB%A7a-Ng%C6%B0%E1%BB%9Di-Han-Kang-Kim-Ngan-d%E1%BB%8Bch"
    },


    # ------------------------------------------------------
    # 04. VÌ SAO TÔI KHÔNG THỂ CẢM THẤY VUI VẺ
    # ------------------------------------------------------

    "vi-sao-toi-khong-the-cam-thay-vui-ve": {
        "title": "Vì sao tôi không thể cảm thấy vui vẻ",
        "author": "Đang cập nhật",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/vi-sao-toi-khong-the-cam-thay-vui-ve.jpg",

        "intro": (
            "Cuốn sách tập trung vào những câu hỏi liên quan đến "
            "cảm xúc, trạng thái tinh thần và lý do con người đôi khi "
            "khó cảm nhận niềm vui trong cuộc sống."
        ),

        "author_words": (
            "Thông tin về tác giả và phần lời tác giả sẽ được bổ sung "
            "sau khi hoàn thiện dữ liệu sách."
        ),

        "themes": [
            "Cảm xúc",
            "Niềm vui",
            "Nội tâm",
            "Tự nhận thức"
        ],

        "reading_link": ""
    },


    # ------------------------------------------------------
    # 05. DÁM BỊ GHÉT
    # ------------------------------------------------------

    "dam-bi-ghet": {
        "title": "Dám bị ghét",
        "author": "Ichiro Kishimi & Fumitake Koga",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/dam-bi-ghet.jpg",

        "intro": (
            "Dám bị ghét trình bày những tư tưởng của Alfred Adler "
            "thông qua cuộc đối thoại giữa một triết gia và một chàng trai trẻ. "
            "Cuốn sách đặt ra những câu hỏi về tự do, trách nhiệm, "
            "cách nhìn nhận bản thân và cách con người thoát khỏi "
            "sự phụ thuộc vào ánh nhìn của người khác."
        ),

        "author_words": (
            "Tác phẩm được xây dựng dựa trên tư tưởng tâm lý học "
            "của Alfred Adler và hướng người đọc đến việc suy nghĩ "
            "về cách mình lựa chọn và chịu trách nhiệm với cuộc sống."
        ),

        "themes": [
            "Tự do",
            "Tự nhận thức",
            "Mối quan hệ",
            "Trách nhiệm",
            "Ánh nhìn của người khác"
        ],

        "reading_link":
            "https://www.trituemedia.vn/uploads/file/dam-bi-ghet.pdf"
    },


    # ------------------------------------------------------
    # 06. KẺ TRỘM SÁCH
    # ------------------------------------------------------

    "ke-trom-sach": {
        "title": "Kẻ trộm sách",
        "author": "Markus Zusak",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/ke-trom-sach.jpg",

        "intro": (
            "Kẻ trộm sách kể về Liesel, một cô bé sống tại Đức "
            "trong thời kỳ Thế chiến thứ hai. Qua sách, tình bạn, "
            "gia đình và những mất mát, tác phẩm khám phá "
            "sức mạnh của ngôn từ và khả năng con người "
            "giữ lại lòng nhân ái trong hoàn cảnh khắc nghiệt."
        ),

        "author_words": (
            "Markus Zusak xây dựng câu chuyện từ góc nhìn đặc biệt, "
            "qua đó làm nổi bật mối quan hệ giữa con người, ngôn từ "
            "và những ký ức được lưu giữ."
        ),

        "themes": [
            "Tuổi thơ",
            "Chiến tranh",
            "Tình bạn",
            "Gia đình",
            "Sức mạnh của ngôn từ"
        ],

        "reading_link": ""
    },


    # ------------------------------------------------------
    # 07. CÂY CAM NGỌT CỦA TÔI
    # ------------------------------------------------------

    "cay-cam-ngot-cua-toi": {
        "title": "Cây cam ngọt của tôi",
        "author": "José Mauro de Vasconcelos",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/cay-cam-ngot-cua-toi.jpg",

        "intro": (
            "Câu chuyện xoay quanh Zezé, một cậu bé có trí tưởng tượng "
            "phong phú và một tâm hồn nhạy cảm. Từ thế giới tuổi thơ, "
            "tác phẩm nói về tình yêu thương, sự cô đơn, tổn thương "
            "và quá trình một đứa trẻ dần hiểu hơn về thế giới người lớn."
        ),

        "author_words": (
            "Tác phẩm mang màu sắc tự truyện và được xây dựng "
            "từ những trải nghiệm giàu cảm xúc về tuổi thơ, "
            "gia đình và sự trưởng thành."
        ),

        "themes": [
            "Tuổi thơ",
            "Gia đình",
            "Tình yêu thương",
            "Cô đơn",
            "Trưởng thành"
        ],

        "reading_link":
            "https://up.nhuttruong.com/file/nhuttruongcom/tbooks/admin/Cay-Cam-Ngot-Cua-Toi-Jose-Mauro-de-Vasconcelos.pdf"
    },


    # ------------------------------------------------------
    # 08. TỘI ÁC VÀ HÌNH PHẠT
    # ------------------------------------------------------

    "toi-ac-va-hinh-phat": {
        "title": "Tội ác và hình phạt",
        "author": "Fyodor Dostoevsky",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/toi-ac-va-hinh-phat.jpg",

        "intro": (
            "Tác phẩm đi sâu vào thế giới nội tâm của Raskolnikov, "
            "một sinh viên nghèo bị cuốn vào những suy tưởng cực đoan "
            "về đạo đức và con người. Sau một hành động phạm tội, "
            "nhân vật phải đối diện với sự giằng xé của lương tâm, "
            "tội lỗi và trách nhiệm."
        ),

        "author_words": (
            "Dostoevsky nổi tiếng với khả năng đi sâu vào những "
            "mâu thuẫn phức tạp trong tâm lý con người, đặc biệt "
            "là những xung đột giữa lý trí, đạo đức và lương tâm."
        ),

        "themes": [
            "Lương tâm",
            "Tội lỗi",
            "Đạo đức",
            "Giằng xé nội tâm",
            "Chuộc lỗi"
        ],

        "reading_link":
            "https://online.fliphtml5.com/oimsx/smll/#p=1"
    },


    # ------------------------------------------------------
    # 09. HOÀNG TỬ BÉ
    # ------------------------------------------------------

    "hoang-tu-be": {
        "title": "Hoàng tử bé",
        "author": "Antoine de Saint-Exupéry",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/hoang-tu-be.jpg",

        "intro": (
            "Hoàng tử bé là một tác phẩm giàu tính biểu tượng, "
            "kể về hành trình của một cậu bé đến từ một tiểu tinh cầu "
            "và những cuộc gặp gỡ với nhiều kiểu người khác nhau. "
            "Qua đó, tác phẩm đặt ra những suy ngẫm về tình yêu, "
            "sự gắn bó, tình bạn và cách con người nhìn thế giới."
        ),

        "author_words": (
            "Saint-Exupéry viết tác phẩm bằng một giọng kể giản dị "
            "nhưng giàu tính suy tưởng, để những câu chuyện tưởng như "
            "dành cho trẻ em cũng có thể gợi ra nhiều câu hỏi đối với người lớn."
        ),

        "themes": [
            "Tình bạn",
            "Tình yêu",
            "Sự gắn bó",
            "Trưởng thành",
            "Cách nhìn cuộc sống"
        ],

        "reading_link":
            "https://nguyentandai.vn/IMG/pdf/hoang-tu-be_2025.pdf"
    },


    # ------------------------------------------------------
    # 10. NHỮNG NGƯỜI KHỐN KHỔ
    # ------------------------------------------------------

    "nhung-nguoi-khon-kho": {
        "title": "Những người khốn khổ",
        "author": "Victor Hugo",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/nhung-nguoi-khon-kho.jpg",

        "intro": (
            "Những người khốn khổ là bức tranh rộng lớn về con người "
            "trong xã hội Pháp thế kỷ XIX. Tác phẩm xoay quanh những "
            "số phận bị đẩy vào nghịch cảnh và đặt ra nhiều câu hỏi "
            "về công lý, lòng nhân ái, đạo đức, tình yêu và khả năng "
            "con người thay đổi cuộc đời mình."
        ),

        "author_words": (
            "Victor Hugo dùng văn chương để thể hiện sự quan tâm sâu sắc "
            "đến những con người bất hạnh và những vấn đề về công lý, "
            "lòng nhân đạo trong xã hội."
        ),

        "themes": [
            "Lòng nhân ái",
            "Công lý",
            "Đạo đức",
            "Nghịch cảnh",
            "Sự thay đổi của con người"
        ],

        "reading_link":
            "https://medialib.qlgd.edu.vn/Uploads/THU_VIEN/shn/2/1002/UserFiles/Nhung-Nguoi-Khon-Kho-c0361c84-6271-490e-a310-d9a2a98ec1c4.pdf"
    },


    # ------------------------------------------------------
    # 11. IM LẶNG – SỨC MẠNH CỦA HƯỚNG NỘI
    # ------------------------------------------------------

    "im-lang": {
        "title": "Im lặng – Sức mạnh của hướng nội",
        "author": "Susan Cain",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/im-lang.jpg",

        "intro": (
            "Cuốn sách tìm hiểu thế giới của những người hướng nội "
            "và vai trò của sự trầm lặng trong xã hội. Tác phẩm "
            "đặt ra những suy ngẫm về tính cách, giao tiếp, khả năng "
            "tập trung và cách mỗi người phát huy thế mạnh riêng."
        ),

        "author_words": (
            "Susan Cain nghiên cứu và viết về những đặc điểm của "
            "người hướng nội, qua đó giúp người đọc nhìn nhận "
            "sự đa dạng trong tính cách con người."
        ),

        "themes": [
            "Tính cách hướng nội",
            "Tâm lý cá nhân",
            "Giao tiếp",
            "Sự tự nhận thức",
            "Khác biệt cá nhân"
        ],

        "reading_link":
            "https://khoahoctamlinh.vn/img/news/2021/12/larger/5646-im-lang-susan-cain-pdf-khoahoctamlinh.vn.pdf"
    },


    # ------------------------------------------------------
    # 12. HAI SỐ PHẬN
    # ------------------------------------------------------

    "hai-so-phan": {
        "title": "Hai số phận",
        "author": "Jeffrey Archer",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/hai-so-phan.jpg",

        "intro": (
            "Hai số phận kể về cuộc đời của hai con người có xuất "
            "thân và hoàn cảnh khác biệt nhưng lại có những con đường "
            "đời gắn bó với nhau. Tác phẩm khai thác tham vọng, "
            "lựa chọn, cạnh tranh và những biến động trong cuộc sống."
        ),

        "author_words": (
            "Jeffrey Archer nổi tiếng với những câu chuyện có cốt "
            "truyện chặt chẽ, nhiều biến cố và những nhân vật "
            "phải đối diện với các lựa chọn quan trọng."
        ),

        "themes": [
            "Số phận",
            "Tham vọng",
            "Gia đình",
            "Lựa chọn",
            "Nghị lực"
        ],

        "reading_link":
            "https://lib.dhhp.edu.vn/KIPOSDATA0/KIPOSSysWebFiles/files/ebook%20s%C3%A1ch/Hai%20s%E1%BB%91%20ph%E1%BA%ADn.pdf"
    },


    # ------------------------------------------------------
    # 13. NHỮNG KẺ ÂU LO
    # ------------------------------------------------------

    "nhung-ke-au-lo": {
        "title": "Những kẻ âu lo",
        "author": "Fredrik Backman",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/nhung-ke-au-lo.jpg",

        "intro": (
            "Những kẻ âu lo là câu chuyện xoay quanh nhiều con người "
            "với những hoàn cảnh, suy nghĩ và nỗi bận tâm khác nhau. "
            "Tác phẩm khai thác những mối quan hệ, sự thấu hiểu "
            "và những khía cạnh phức tạp trong đời sống con người."
        ),

        "author_words": (
            "Fredrik Backman là nhà văn Thụy Điển, thường xây dựng "
            "những câu chuyện đời thường với các nhân vật có tính cách "
            "đặc biệt và nhiều chiều sâu cảm xúc."
        ),

        "themes": [
            "Lo âu",
            "Cảm xúc",
            "Sự thấu hiểu",
            "Các mối quan hệ",
            "Lòng trắc ẩn"
        ],

        "reading_link":
            "https://vi.z-library.sk/book/ojL8NlynjL/nh%E1%BB%AFng-k%E1%BA%BB-%C3%82u-lo.html?dsource=recommend"
    },


    # ------------------------------------------------------
    # 14. BỐ CON CÁ GAI
    # ------------------------------------------------------

    "bo-con-ca-gai": {
        "title": "Bố con cá gai",
        "author": "Cho Chang-in",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/bo-con-ca-gai.jpg",

        "intro": (
            "Bố con cá gai là câu chuyện cảm động về tình cha con, "
            "tình yêu thương và sự hy sinh trong gia đình. Tác phẩm "
            "khắc họa những cảm xúc sâu sắc của con người trước "
            "khó khăn và những thử thách của cuộc sống."
        ),

        "author_words": (
            "Cho Chang-in là nhà văn Hàn Quốc, được biết đến "
            "qua những tác phẩm khai thác tình cảm gia đình "
            "và những khía cạnh giàu cảm xúc của con người."
        ),

        "themes": [
            "Tình cha con",
            "Gia đình",
            "Hy sinh",
            "Tình yêu thương",
            "Nghị lực"
        ],

        "reading_link":
            "https://taisachpdfmienphi.com/thu-vien-sach/bo-con-ca-gai-3816"
    },


    # ------------------------------------------------------
    # 15. TRƯỜNG CA ACHILLES
    # ------------------------------------------------------

    "truong-ca-achilles": {
        "title": "Trường ca Achilles",
        "author": "Madeline Miller",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/truong-ca-achilles.jpg",

        "intro": (
            "Trường ca Achilles kể lại câu chuyện thần thoại Hy Lạp "
            "về Achilles qua một góc nhìn giàu cảm xúc. Tác phẩm "
            "khai thác tình bạn, tình cảm, danh dự, lựa chọn "
            "và những mâu thuẫn trong số phận con người."
        ),

        "author_words": (
            "Madeline Miller là nhà văn chuyên khai thác thần thoại "
            "Hy Lạp dưới góc nhìn hiện đại, chú trọng thế giới "
            "nội tâm và những mối quan hệ giữa các nhân vật."
        ),

        "themes": [
            "Thần thoại Hy Lạp",
            "Tình bạn",
            "Tình cảm",
            "Danh dự",
            "Số phận"
        ],

        "reading_link":
            "https://thcstaymo.thuvien.edu.vn/tai-lieu/sach-dien-tu/truong-ca-achilles-1466267"
    },


    # ------------------------------------------------------
    # 16. ÔNG GIÀ VÀ BIỂN CẢ
    # ------------------------------------------------------

    "ong-gia-va-bien-ca": {
        "title": "Ông già và biển cả",
        "author": "Ernest Hemingway",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/ong-gia-va-bien-ca.jpg",

        "intro": (
            "Tác phẩm kể về cuộc hành trình của ông lão đánh cá "
            "Santiago trên biển cả. Qua cuộc đối đầu với thiên nhiên, "
            "tác phẩm gợi ra những suy ngẫm về ý chí, lòng kiên trì, "
            "phẩm giá và sức mạnh tinh thần của con người."
        ),

        "author_words": (
            "Ernest Hemingway là nhà văn Mỹ nổi tiếng với phong cách "
            "viết cô đọng, giản dị nhưng chứa đựng nhiều tầng ý nghĩa."
        ),

        "themes": [
            "Ý chí",
            "Nghị lực",
            "Sự kiên trì",
            "Phẩm giá",
            "Con người và thiên nhiên"
        ],

        "reading_link":
            "https://hoavouu.com/images/file/NtM19mAx0QgQAAwL/ong-gia-va-bien-ca-ernest-hemingway.pdf"
    },


    # ------------------------------------------------------
    # 17. CHIẾN BINH CẦU VỒNG
    # ------------------------------------------------------

    "chien-binh-cau-vong": {
        "title": "Chiến binh cầu vồng",
        "author": "Andrea Hirata",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/chien-binh-cau-vong.jpg",

        "intro": (
            "Chiến binh cầu vồng kể về hành trình học tập của "
            "một nhóm học sinh tại một ngôi trường nghèo ở Indonesia. "
            "Tác phẩm làm nổi bật sức mạnh của tri thức, tình bạn, "
            "ước mơ và niềm tin vào giáo dục."
        ),

        "author_words": (
            "Andrea Hirata là nhà văn Indonesia, thường khai thác "
            "những câu chuyện về giáo dục, tuổi thơ và khát vọng "
            "vươn lên trong hoàn cảnh khó khăn."
        ),

        "themes": [
            "Giáo dục",
            "Tình bạn",
            "Ước mơ",
            "Tuổi thơ",
            "Nghị lực"
        ],

        "reading_link":
            "https://medialib.qlgd.edu.vn/Uploads/THU_VIEN/shn/2/530/UserFiles/chien_binh_cau_vong__andrea_hirata.pdf"
    },


    # ------------------------------------------------------
    # 18. ĐƯỢC HỌC
    # ------------------------------------------------------

    "duoc-hoc": {
        "title": "Được học",
        "author": "Tara Westover",
        "category": "Văn học + Tâm lý học",
        "cover": "images/books/duoc-hoc.jpg",

        "intro": (
            "Được học là cuốn hồi ký kể về hành trình của Tara "
            "Westover từ một tuổi thơ ít được tiếp cận với giáo dục "
            "đến khi bước vào môi trường học thuật. Tác phẩm đặt ra "
            "những suy ngẫm về tri thức, gia đình, bản sắc cá nhân "
            "và khả năng tự định hình cuộc đời."
        ),

        "author_words": (
            "Tara Westover là nhà văn người Mỹ, được biết đến "
            "qua cuốn hồi ký kể lại hành trình học tập và "
            "những thay đổi trong nhận thức của bản thân."
        ),

        "themes": [
            "Giáo dục",
            "Gia đình",
            "Bản sắc cá nhân",
            "Tri thức",
            "Trưởng thành"
        ],

        "reading_link":
            "https://medialib.qlgd.edu.vn/Uploads/THU_VIEN/shn/2/2053/UserFiles/Duoc-Hoc---Tara-Westover-feae70e9-0900-46e8-927c-8bf29698b80d.pdf"
    }

}


# ==========================================================
# RESEARCH BOOK DATA
# MINDLIBRARY - RESEARCH COLLECTION
# TOTAL: 10 RESOURCES
# ==========================================================

RESEARCH_BOOKS = {

    "1": {
        "title": "Giáo trình Tâm lý học đại cương",
        "author": "Nguyễn Quang Uẩn (chủ biên)",
        "category": "PSYCHOLOGY · TEXTBOOK",
        "icon": "🧠",

        "description": (
            "Giáo trình Tâm lý học đại cương cung cấp những kiến thức "
            "nền tảng về tâm lý con người, các quá trình tâm lý và "
            "những đặc điểm cơ bản của đời sống tinh thần.\n\n"
            "Tài liệu giúp người đọc tìm hiểu cách con người nhận thức, "
            "ghi nhớ, tư duy, hình thành cảm xúc và điều chỉnh hành vi. "
            "Đây là tài liệu nền tảng để tiếp cận các lĩnh vực tâm lý học "
            "chuyên sâu hơn."
        ),

        "highlights": [
            "Những vấn đề chung của tâm lý học.",
            "Các quá trình nhận thức và cảm xúc.",
            "Ý chí, nhân cách và những thuộc tính tâm lý.",
            "Cơ sở để tìm hiểu hành vi và đời sống tinh thần."
        ],

        "link": "https://thuvien.kgc.edu.vn/bitstream/123456789/2626/1/0112.%20GT%20tam%20ly%20hoc%20dai%20cuong%20-%20Nguyen%20Quang%20Uan.pdf",
        "link_label": "Mở tài liệu PDF"
    },


    "2": {
        "title": "Giáo trình Tâm lý học phát triển",
        "author": "Dương Thị Diệu Hoa (chủ biên)",
        "category": "DEVELOPMENTAL PSYCHOLOGY",
        "icon": "🌱",

        "description": (
            "Giáo trình tập trung tìm hiểu sự phát triển tâm lý của con "
            "người qua các giai đoạn khác nhau trong cuộc đời.\n\n"
            "Tài liệu giúp người đọc hiểu được những thay đổi về nhận "
            "thức, cảm xúc, hành vi và nhân cách trong quá trình trưởng "
            "thành. Qua đó, người đọc có thể hiểu rõ hơn sự khác biệt "
            "tâm lý giữa trẻ em, thanh thiếu niên và người trưởng thành."
        ),

        "highlights": [
            "Các quy luật phát triển tâm lý.",
            "Đặc điểm tâm lý theo từng giai đoạn lứa tuổi.",
            "Sự phát triển nhận thức và nhân cách.",
            "Vai trò của môi trường và giáo dục đối với sự phát triển."
        ],

        "link": "https://lms.docom.edu.vn/wp-content/uploads/2021/05/Giao-trinh-Tam-ly-hoc-phat-trien.pdf",
        "link_label": "Mở tài liệu PDF"
    },


    "3": {
        "title": "Giáo trình Tâm lí học sáng tạo",
        "author": "Huỳnh Văn Sơn",
        "category": "CREATIVITY",
        "icon": "💡",

        "description": (
            "Tài liệu tìm hiểu những vấn đề liên quan đến hoạt động "
            "sáng tạo và khả năng sáng tạo của con người.\n\n"
            "Nội dung giúp người đọc tiếp cận các yếu tố tâm lý có liên "
            "quan đến tư duy sáng tạo, cách hình thành ý tưởng và những "
            "điều kiện góp phần thúc đẩy khả năng sáng tạo."
        ),

        "highlights": [
            "Khái niệm và đặc điểm của hoạt động sáng tạo.",
            "Các yếu tố tâm lý liên quan đến sáng tạo.",
            "Tư duy và quá trình hình thành ý tưởng.",
            "Những điều kiện thúc đẩy khả năng sáng tạo."
        ],

        "link": "https://www.studocu.vn/vn/document/truong-dai-hoc-cong-thuong-tp-ho-chi-minh/phuong-phap-su-pham/21-good/84934218?sid=7b0fa9bf-2e73-4adf-a70a-85395679712b1795931480",
        "link_label": "Xem tài liệu trên Studocu"
    },


    "4": {
        "title": "Sức mạnh của thói quen",
        "author": "Charles Duhigg",
        "category": "HABITS · BEHAVIOR",
        "icon": "🔄",

        "description": (
            "Sức mạnh của thói quen (The Power of Habit) khám phá cách "
            "những thói quen được hình thành, duy trì và thay đổi.\n\n"
            "Tác phẩm giới thiệu mô hình vòng lặp thói quen gồm tín hiệu, "
            "hành động và phần thưởng. Qua những câu chuyện và ví dụ, "
            "tác giả giúp người đọc hiểu vai trò của thói quen trong "
            "hành vi cá nhân, tổ chức và đời sống xã hội."
        ),

        "highlights": [
            "Cơ chế hình thành và duy trì thói quen.",
            "Vòng lặp tín hiệu – hành động – phần thưởng.",
            "Ảnh hưởng của thói quen đến hành vi.",
            "Cách nhận diện và thay đổi những thói quen."
        ],

        "link": "https://khoahoctamlinh.vn/img/news/2021/12/larger/5446-suc-manh-cua-thoi-quen-pdf-khoahoctamlinh.vn.pdf",
        "link_label": "Mở tài liệu PDF"
    },


    "5": {
        "title": "Phi lý trí",
        "author": "Dan Ariely",
        "category": "BEHAVIORAL ECONOMICS",
        "icon": "⚖️",

        "description": (
            "Phi lý trí (Predictably Irrational) nghiên cứu những yếu tố "
            "khiến con người đưa ra quyết định không hoàn toàn hợp lý.\n\n"
            "Thông qua các thí nghiệm và tình huống thực tế, tác giả "
            "phân tích cách cảm xúc, kỳ vọng, sự so sánh và môi trường "
            "xung quanh tác động đến lựa chọn của mỗi người."
        ),

        "highlights": [
            "Những sai lệch trong quá trình ra quyết định.",
            "Ảnh hưởng của cảm xúc đến lựa chọn.",
            "Vai trò của kỳ vọng và sự so sánh.",
            "Tâm lý học trong hành vi kinh tế."
        ],

        "link": "https://mekongstartup.vn/public/upload/files/Phi%20L%C3%BD%20Tr%C3%AD_EAF88EAAB6C94A849DE6A4B8103C1A6A.pdf",
        "link_label": "Mở tài liệu PDF"
    },


    "6": {
        "title": "Tâm lý học hành vi",
        "author": "Khương Nguy",
        "category": "BEHAVIORAL PSYCHOLOGY",
        "icon": "👤",

        "description": (
            "Tài liệu tập trung vào việc tìm hiểu hành vi của con người "
            "và những yếu tố tâm lý có liên quan đến hành động.\n\n"
            "Người đọc có thể tiếp cận các vấn đề về hành vi, phản ứng, "
            "tác động của môi trường và những yếu tố ảnh hưởng đến "
            "cách con người ứng xử trong cuộc sống."
        ),

        "highlights": [
            "Những vấn đề cơ bản về tâm lý học hành vi.",
            "Mối liên hệ giữa kích thích và phản ứng.",
            "Ảnh hưởng của môi trường đến hành vi.",
            "Ứng dụng kiến thức hành vi trong đời sống."
        ],

        "link": "https://pharma360.vn/pdf/tam-ly-hoc-hanh-vi-khuong-nguy.pdf",
        "link_label": "Mở tài liệu PDF"
    },


    "7": {
        "title": "Tâm lí học đám đông",
        "author": "Gustave Le Bon",
        "category": "SOCIAL PSYCHOLOGY",
        "icon": "👥",

        "description": (
            "Tâm lí học đám đông (Psychologie des foules) là tác phẩm "
            "kinh điển nghiên cứu những đặc điểm tâm lý của con người "
            "khi tham gia vào một tập thể đông người.\n\n"
            "Tác phẩm bàn về sự ảnh hưởng của đám đông đến suy nghĩ, "
            "cảm xúc và hành vi cá nhân, đồng thời phân tích vai trò "
            "của niềm tin, sự lan truyền và tác động tập thể."
        ),

        "highlights": [
            "Đặc điểm tâm lý của đám đông.",
            "Ảnh hưởng của tập thể đến cá nhân.",
            "Sự lan truyền cảm xúc và niềm tin.",
            "Mối quan hệ giữa cá nhân và cộng đồng."
        ],

        "link": "https://dulieu.tailieuhoctap.vn/books/giao-duc-dai-cuong/tam-ly-hoc/file_goc_773242.pdf",
        "link_label": "Mở tài liệu PDF"
    },


    "8": {
        "title": "Tâm lý học xã hội",
        "author": "C. George Boeree",
        "category": "SOCIAL PSYCHOLOGY",
        "icon": "🌐",

        "description": (
            "Tài liệu giới thiệu những vấn đề cơ bản của tâm lý học "
            "xã hội, lĩnh vực nghiên cứu cách suy nghĩ, cảm xúc và "
            "hành vi của con người chịu ảnh hưởng từ người khác.\n\n"
            "Nội dung giúp người đọc tìm hiểu sự tương tác xã hội, "
            "ảnh hưởng của nhóm, thái độ và những yếu tố hình thành "
            "hành vi trong môi trường cộng đồng."
        ),

        "highlights": [
            "Khái niệm và phạm vi của tâm lý học xã hội.",
            "Ảnh hưởng xã hội đến suy nghĩ và hành vi.",
            "Thái độ và sự tương tác giữa con người.",
            "Vai trò của nhóm và môi trường xã hội."
        ],

        "link": "https://www.studocu.vn/vn/document/dai-hoc-khoa-hoc-xa-hoi-va-nhan-van-dai-hoc-quoc-gia-thanh-pho-ho-chi-minh/tam-ly-hoc-xa-hoi-lop-1/tam-ly-hoc-xa-hoi-boeree-tam-ly-hoc-xa-hoi/81544762?sid=7b0fa9bf-2e73-4adf-a70a-85395679712b1795931789",
        "link_label": "Xem tài liệu trên Studocu"
    },


    "9": {
        "title": "Tâm lý học đường: Thực hành tốt khi làm việc trong nhà trường",
        "author": "Trần Thành Nam và Nguyễn Phương Hồng Ngọc",
        "category": "SCHOOL PSYCHOLOGY",
        "icon": "🏫",

        "description": (
            "Tài liệu đề cập đến hoạt động tâm lý học trong môi trường "
            "trường học, tập trung vào việc hỗ trợ học sinh và xây dựng "
            "môi trường giáo dục tích cực.\n\n"
            "Nội dung có thể giúp người đọc tìm hiểu vai trò của công "
            "tác tâm lý học đường, cách tiếp cận những khó khăn của "
            "học sinh và sự phối hợp giữa nhà trường với các bên liên quan."
        ),

        "highlights": [
            "Vai trò của công tác tâm lý học đường.",
            "Hỗ trợ học sinh trong môi trường giáo dục.",
            "Nhận diện những khó khăn tâm lý ở học sinh.",
            "Phối hợp giữa nhà trường và các bên liên quan."
        ],

        "link": "https://www.researchgate.net/publication/353547135_Huong_dan_cong_tac_Tam_ly_hoc_Truong_hoc_trong_truong_trung_hoc",
        "link_label": "Xem tài liệu trên ResearchGate"
    },


    "10": {
        "title": "Tài liệu hướng dẫn Hỗ trợ tâm lý xã hội (PSS)",
        "author": "INEE – Inter-agency Network for Education in Emergencies",
        "category": "PSYCHOSOCIAL SUPPORT",
        "icon": "❤️",

        "description": (
            "Tài liệu hướng dẫn về hỗ trợ tâm lý xã hội (Psychosocial "
            "Support – PSS), tập trung vào việc tạo điều kiện để cá nhân "
            "và cộng đồng duy trì sức khỏe tinh thần và khả năng thích ứng.\n\n"
            "Đây là nguồn tham khảo liên quan đến việc xây dựng môi "
            "trường hỗ trợ, quan tâm đến nhu cầu tâm lý và tăng cường "
            "sự phối hợp trong hoạt động giáo dục."
        ),

        "highlights": [
            "Khái niệm hỗ trợ tâm lý xã hội (PSS).",
            "Vai trò của môi trường an toàn và hỗ trợ.",
            "Nhu cầu tâm lý xã hội trong giáo dục.",
            "Định hướng hỗ trợ cá nhân và cộng đồng."
        ],

        "link": "https://articles.unesco.org/sites/default/files/medias/fichiers/2025/12/PSS%20Guidance%20Note_VIE%20FINAL.pdf",
        "link_label": "Mở tài liệu PDF"
    }

}


# ==========================================================
# LITERATURE + PSYCHOLOGY BOOK DETAIL
# ==========================================================

def book_detail(request, book_id):
    book = BOOKS.get(book_id)

    if not book:
        raise Http404("Không tìm thấy sách.")

    return render(
        request,
        "core/book_detail.html",
        {
            "book": book,
        }
    )


# ==========================================================
# RESEARCH LIBRARY
# ==========================================================

def research(request):
    return render(request, "core/research.html")


def research_book_detail(request):
    book_id = request.GET.get("id")

    book = RESEARCH_BOOKS.get(book_id)

    if not book:
        raise Http404("Không tìm thấy tài liệu nghiên cứu.")

    return render(
        request,
        "core/research_book_detail.html",
        {
            "book": book,
            "book_id": book_id
        }
    )