
# Phần E. Câu hỏi vặn và câu hỏi bẫy

Những câu dưới đây có ý thử phản ứng. Cách chung: không cãi, công nhận phần đúng, rồi đưa bằng chứng có trong báo cáo.

### E1. "Các em chỉ ghép các mô hình có sẵn, có gì mới đâu?"

*[P]*

::: {custom-style="Trả lời"}
Dạ, đúng là phần lớn thành phần là của người khác, và báo cáo ghi rõ điều đó ở Bảng 1.3 và slide đóng góp. Phần mới của nhóm em là LBR: học sửa biên và chấm lại hộp sau mô hình, đo được bằng số. Ngoài mẫu, LBR nâng F1 micro từ 0,2342 lên 0,3332; trên tập kiểm tra từ 0,1806 lên 0,2965, khoảng tin cậy của hiệu không chứa 0. Trong khi đó bảy hướng đổi mô hình đều không vượt hệ cơ sở. Phần còn lại, nhóm em gọi đúng tên là áp dụng và mở rộng.
:::

### E2. "Tăng 64% nghe như quảng cáo. Thực ra chỉ tăng 0,12."

*[P]*

::: {custom-style="Trả lời"}
Dạ, thầy nói đúng, hiệu tuyệt đối là +0,1159, khoảng tin cậy [+0,0741; +0,1593]. Slide ghi phần trăm để dễ thấy độ lớn tương đối, nhưng số chính trong báo cáo là số tuyệt đối kèm khoảng tin cậy. Mức tuyệt đối 0,2965 vẫn thấp, khoảng 51% mức đồng thuận giữa hai lần gán nhãn, và nhóm em ghi mục tiêu SED là "đạt một phần".
:::

### E3. "Tập kiểm tra có 139 bản ghi, quá nhỏ để kết luận."

*[P]*

::: {custom-style="Trả lời"}
Dạ, nhỏ thật, và vì vậy nhóm em không dựa vào một con số. Mọi hiệu đều kèm khoảng tin cậy bootstrap theo bản ghi; hiệu nào có khoảng chứa 0 thì không gọi là cải thiện, như Câu hỏi 1 hay hệ cơ sở so với hệ mốc. Với LBR, ngoài tập kiểm tra còn có 564 bản ghi ngoài mẫu cho kết quả cùng hướng. Mỗi bản ghi dài và chứa nhiều sự kiện: tập kiểm tra có 740 sự kiện tham chiếu.
:::

### E4. "LBR được nghĩ ra sau khi xem lỗi, vậy kết quả thiên lệch có lợi cho nó."

*[P]*

::: {custom-style="Trả lời"}
Dạ, LBR được nghĩ ra từ phân tích lỗi trên dự đoán ngoài mẫu, không phải trên tập kiểm tra. Báo cáo nói thẳng ở mục 6.8: hướng thử do kết quả trước gợi ý. Để hạn chế thiên lệch, nhóm em đánh giá LBR bằng học chéo lồng nhau, khóa cấu hình trước, rồi mới đo tập kiểm tra. Kết quả trên tập kiểm tra (+0,1159) không thấp hơn kết quả ngoài mẫu (+0,0990), là dấu hiệu LBR không chỉ khớp với dữ liệu dùng để thiết kế.
:::

### E5. "Ràng buộc bằng ngữ pháp thì đương nhiên 0 ảo giác. Đo để làm gì?"

*[P]*

::: {custom-style="Trả lời"}
Dạ đúng, Bảng 1.3 ghi rõ 0 ảo giác "có được nhờ cấu tạo của ngữ pháp". Nhóm em đo vì ba lý do. Một, để kiểm cài đặt đúng: ngữ pháp sai thì số sẽ khác 0. Hai, cái cần đo là cái giá của ràng buộc: bỏ sót tăng khi danh sách dày (0,081 với LBR ứng dụng), và cách ràng buộc + phủ khắc phục được. Ba, so với nhãn gốc thì mọi cách sinh vẫn bỏ sót 34% đến 42% số lớp có thật; con số này cho thấy lỗi nằm ở SED chứ không ở bộ sinh, và chỉ đo mới biết.
:::

### E6. "Câu hỏi 1 âm tính, vậy DataSEC vô dụng. Sao còn giữ?"

*[P]*

::: {custom-style="Trả lời"}
Dạ, với SED trên DataSED, học thêm DataSEC không tạo khác biệt đo được, và nhóm em báo đúng như vậy. Kết quả âm tính có giá trị: người sau không phải thử lại, và nhờ kiểm trùng trước nên đây là phép đo sạch. Bản thân mô hình phân loại DataSEC đạt macro-F1 0,8466. Hệ thống cuối không phụ thuộc vào DataSEC: hệ cơ sở dùng Frame-MobileNet học trước trên AudioSet.
:::

### E7. "Câu hỏi 3 bác bỏ giả thuyết, sao vẫn ghi RAG là đóng góp?"

*[T]*

::: {custom-style="Trả lời"}
Dạ, đóng góp 4 là RAG trên dòng thời gian sự kiện có điều kiện thời gian giữa hai sự kiện, không phải khẳng định "kết hợp tốt hơn". Câu hỏi 3 hỏi kết hợp có tốt hơn từng thành phần không, và câu trả lời ở chỉ số nDCG@10 là không, báo cáo ghi nguyên văn. Từ việc tìm ra nguyên nhân, nhóm em có chế độ bổ sung, cao hơn cả hai ở cả bốn kho. Câu trả lời ở mọi cấu hình có tỷ lệ khẳng định thiếu bằng chứng bằng 0.
:::

### E8. "Chỉ ngữ nghĩa cao hơn kết hợp, vậy sao không dùng luôn chỉ ngữ nghĩa?"

*[T]*

::: {custom-style="Trả lời"}
Dạ, vì chỉ ngữ nghĩa không tôn trọng điều kiện: chỉ khoảng 27% kết quả của nó thỏa bộ lọc. Nếu người dùng hỏi "chim hót trước còi xe" mà hệ trả bản ghi không có còi xe làm bằng chứng thì câu trả lời sai. Chế độ bổ sung giữ phần thỏa bộ lọc làm bằng chứng và chỉ lấp chỗ trống bằng kết quả gần nghĩa, có gắn nhãn "gần khớp".
:::

### E9. "LBR ứng dụng chọn sau khi xem ngoài mẫu, tức là chọn theo kết quả."

*[P]*

::: {custom-style="Trả lời"}
Dạ đúng, nên nó không phải số chính. LBR ứng dụng được ghi trước khi mở tập kiểm tra nhưng sau khi xem kết quả ngoài mẫu của LBR chính; báo cáo gọi nó là cấu hình cho ứng dụng. Số chính của khóa luận là của LBR chính.
:::

### E10. "Các em tự đặt chỉ số ảo giác rồi tự chấm, khách quan không?"

*[P]*

::: {custom-style="Trả lời"}
Dạ, nhóm em kiểm bộ đo theo hai cách. Một, một người đọc đối chiếu 60 mô tả: từ điển cụm từ đạt độ chính xác 0,896 và độ đầy đủ 0,936. Hai, cố tình chèn nguồn âm sai: bộ đo bắt được 1859/1860 ca nếu nguồn âm thuộc 21 lớp, nhưng chỉ 62% nếu nằm ngoài hệ lớp. Vì vậy báo cáo gọi tỷ lệ ảo giác của cách viết tự do là cận dưới. Hạn chế là mới đối chiếu với một người đọc.
:::

### E11. "Thầy đưa một tệp âm thanh bất kỳ, hệ thống chạy được không?"

*[T]*

::: {custom-style="Trả lời"}
Dạ chạy được nếu tệp là WAV, FLAC, OGG hoặc MP3, không quá 50 MB và không dài hơn 600 giây. Nhưng kết quả có thể kém nếu âm thanh khác xa hai bộ dữ liệu, hoặc chứa âm ngoài 21 lớp; nhóm em chưa đo trường hợp đó.
:::

::: {custom-style="Lưu ý"}
Nếu thầy muốn thử ngay: tải lên, chờ vài giây, chỉ vào dòng thời gian và nói rõ đây là dữ liệu ngoài phân bố. Đừng giải thích kết quả sai bằng suy đoán; nói "đây là trường hợp nhóm em chưa đánh giá".
:::

### E12. "Hai bộ dữ liệu cùng tác giả, vậy kết quả chỉ đúng trên dữ liệu của họ."

*[P]*

::: {custom-style="Trả lời"}
Dạ đúng, đó là hạn chế lớn nhất, ghi ở mục 7.3. Mọi kết quả chỉ nói về DataSED; LBR chưa thử trên bộ dữ liệu khác. Hướng ưu tiên nhất của nhóm em là thu bản ghi tại Việt Nam và đánh giá trên đó.
:::

### E13. "Báo cáo dày vậy, nhưng phần nào em tự viết?"

*[P, T]*

::: {custom-style="Trả lời"}
Dạ, nhóm em có dùng trợ lý AI và đã khai báo (câu D21). Nội dung, số liệu và kết luận là của nhóm: mọi số sinh từ script và chạy lại được, mọi nguồn được nhóm đọc toàn văn. Em sẵn sàng giải thích bất kỳ bước nào trên Hình 4.1 hay bất kỳ bảng nào thầy chọn.
:::

# Phần F. Tình huống trên hội trường

| Tình huống | Cách xử lý |
|---|---|
| Demo không chạy hoặc máy treo | Không sửa trước hội đồng. Nói: "Dạ, nhóm em có ảnh chụp giao diện ở slide 13", chuyển sang slide đó. Ảnh cũng có trong báo cáo (Hình 5.5, 5.6). |
| llama.cpp không chạy khi demo | Bỏ bước câu hỏi tự nhiên; đặt bộ lọc bằng thẻ rồi bấm tìm. Nói: "Dạ, khi bộ hiểu câu hỏi không chạy, người dùng vẫn đặt bộ lọc tay được; đây là thiết kế có chủ ý." |
| Câu hỏi ngoài phạm vi, không biết | "Dạ, phần này nhóm em chưa làm (chưa đo). Theo em hiểu thì …; nhóm em xin ghi nhận để làm tiếp." Không bịa số. |
| Thầy đọc nhầm một số | Lịch sự chỉ đúng bảng: "Dạ, số đó ở Bảng 6.6; giá trị là …". Không nói "thầy nhầm". |
| Hai bạn trả lời khác nhau | Người phụ trách phần đó trả lời chính (xem A12); người kia chỉ bổ sung, không sửa lời bạn trước hội đồng. |
| Hết giờ trình bày | Bỏ slide 6, 12, 13 trước (có thể hỏi lại sau); giữ slide 9, 10, 14, 15, 18. Mỗi slide còn lại nói một câu. |
| Câu hỏi dài nhiều ý | Nhắc lại các ý: "Dạ, thầy hỏi ba ý: …", rồi trả lời theo thứ tự. |
| Thầy phê bình gay gắt | Cảm ơn, công nhận phần đúng, nói điều nhóm đã làm và điều còn hạn chế. Không cãi. |
| Thầy hỏi chi tiết mã | Biết chỗ: LBR ở `ml/postprocessing/boundary_refine.py`, `lbr_crossfit.py`, `lbr_apply.py`; cSEBB ở `ml/postprocessing/sebb.py`; điều kiện thời gian ở `ml/retrieval/temporal.py`; câu trả lời ở `ml/retrieval/answer.py`; mô tả có ràng buộc ở `ml/captioning/constrained.py`. |
| Thầy yêu cầu mở báo cáo | Mở `KHOA_LUAN_v3.pdf`, dùng danh mục bảng/hình để nhảy trang. Nên đánh dấu sẵn Bảng 6.6, 6.7, 6.9, 6.10 và Hình 4.1. |

# Phần G. Định nghĩa nền tảng nói được trong 20 giây

Hội đồng đôi khi hỏi khái niệm cơ bản để kiểm tra hiểu biết. Mỗi dòng là một câu trả lời ngắn.

| Khái niệm | Giải thích ngắn |
|---|---|
| Phổ log-mel | Biểu diễn âm thanh theo thời gian và tần số; trục tần số theo thang mel gần với tai người, năng lượng lấy log. Là đầu vào của mô hình. |
| CNN | Mạng tích chập: học các mẫu cục bộ trên phổ, như một vệt năng lượng ở dải tần nào đó. |
| GRU, BiGRU | Mạng hồi quy học quan hệ theo thời gian; BiGRU đọc chuỗi theo cả hai chiều. |
| Transformer | Kiến trúc dùng cơ chế chú ý, mỗi vị trí nhìn được mọi vị trí khác trong chuỗi. BEATs là một mô hình transformer cho âm thanh. |
| Học chuyển giao | Lấy mô hình đã học trên dữ liệu lớn (AudioSet) rồi học tiếp trên dữ liệu nhỏ của bài toán. |
| Sigmoid và entropy chéo nhị phân | Mỗi lớp một xác suất độc lập; hàm mất mát phạt từng lớp riêng. Phù hợp khi nhiều âm vang cùng lúc. |
| Mixup | Trộn hai mẫu và nhãn của chúng theo cùng tỷ lệ để mô hình bớt học thuộc. |
| Vector nhúng (embedding) | Biến văn bản thành vector sao cho câu gần nghĩa có vector gần nhau. |
| Độ tương đồng cosine | Cosine của góc giữa hai vector; càng gần 1 thì càng cùng hướng, tức càng gần nghĩa. |
| HNSW | Chỉ mục tìm láng giềng gần đúng theo đồ thị nhiều tầng; tìm vector gần nhất nhanh mà không phải so với mọi vector. |
| Bootstrap | Lấy mẫu lại có hoàn lại nhiều lần từ dữ liệu kiểm tra để ước lượng độ dao động của một chỉ số. |
| Kiểm định t Welch | So trung bình hai nhóm khi phương sai hai nhóm có thể khác nhau; ở đây là điểm của các lần huấn luyện hai nhánh. |
| ECE | Sai số hiệu chuẩn kỳ vọng: đo xác suất mô hình nói có khớp tần suất đúng thật hay không. |
| PSDS | Điểm phát hiện âm thanh đa âm: diện tích dưới đường cong đánh đổi phát hiện đúng và báo nhầm, quét toàn bộ ngưỡng. |
| nDCG@10 | Chỉ số xếp hạng: thưởng kết quả liên quan đứng cao trong 10 kết quả đầu, chuẩn hóa về 0 đến 1. |
| Cây tăng cường gradient (GBM) | Ghép nhiều cây quyết định nhỏ, cây sau sửa sai số của các cây trước. Khác rừng ngẫu nhiên, nơi các cây học độc lập rồi lấy trung bình. |
| Học chéo lồng nhau | Chia dữ liệu thành nhiều phần; mô hình chấm phần nào thì không học trên phần đó, kể cả khi chọn ngưỡng. |
| Quá khớp | Mô hình học thuộc dữ liệu học nên đúng trên đó nhưng sai trên dữ liệu mới. |
| Lượng tử hóa | Lưu trọng số mô hình bằng ít bit hơn để nhẹ và nhanh hơn, đổi lại sai số nhỏ. |
| Ngữ pháp GBNF | Luật viết dạng văn phạm, ép mô hình ngôn ngữ chỉ sinh chuỗi hợp luật tại mỗi bước sinh. |
| RAG | Truy hồi thông tin liên quan trước, rồi sinh câu trả lời dựa trên phần đã truy hồi, để câu trả lời có nguồn. |

# Phần H. Khi hội đồng hỏi: "Các em có câu hỏi gì không?"

Nên hỏi lại một câu ngắn, cho thấy nhóm muốn làm tiếp. Không hỏi về điểm. Chọn một trong các câu:

1. Dạ, nhóm em muốn thu bản ghi thực tế tại Việt Nam để đánh giá tiếp. Thầy có thể gợi ý nguồn dữ liệu hoặc đơn vị quan trắc tiếng ồn nào phù hợp không ạ?
2. Dạ, theo thầy, kết quả LBR trên DataSED có đủ để nhóm em viết thành bài báo hội nghị không, và nên bổ sung thí nghiệm gì trước ạ?
3. Dạ, trong các đóng góp nhóm em vừa trình bày, theo thầy phần nào nên nhấn mạnh hơn trong bản cuối ạ?

Nếu đã hết giờ: "Dạ, nhóm em không có câu hỏi thêm ạ. Nhóm em cảm ơn thầy cô đã góp ý."
