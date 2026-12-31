# protoguard-lab

Kiểm chứng số học (census) các con số trong abstract của "ProtoGuard:
Safe and Token-Efficient LLM Agent Interaction Through Formal Protocols"
— khung điều phối đội agent LLM bằng giao thức hình thức (multiparty
session types): LLM soạn giao thức toàn cục, kiểm chứng/làm mịn tính
hợp lệ hình thức, suy ra hợp đồng từng vai trò, rồi cưỡng chế lúc chạy
bằng prompt, giám sát xác định, cổng chặn trước khi giao và lập lịch
theo giao thức.

**Nguồn:** arXiv:2612.48936, Chen, Hamayun, Hou, Li, Nguyen, Yoshida,
nộp 30/12/2026. Chỉ đọc abstract chính thức trên arXiv; không chạy hệ
gốc. Mọi tỉ lệ chính xác dùng `Fraction`, thư viện chuẩn thuần.

## Abstract nói gì

- Trên các benchmark/model đa dạng, goal completion rate (GCR) trung
  bình macro tăng từ **4,1%** (skills-only: chỉ hướng dẫn từng vai trò,
  không hỗ trợ giao thức) lên **98,9%** (cấu hình đầy đủ), đồng thời
  cưỡng chế lúc chạy loại bỏ vi phạm giao thức đã giao (delivered).
- Thời gian chạy trung bình giảm **249,6 giây → 47,6 giây**; chi phí
  token lúc chạy mỗi trial giảm **91,5%**.
- Ba workflow baseline bên ngoài đạt tối đa **22,6%** GCR.
- Abstract không in: tên/số benchmark và LLM, số setting benchmark×model,
  số trial từng setting, GCR từng setting, CI/seed/độ phân tán, số vi
  phạm bị chặn (chỉ nói vi phạm đã giao bị loại bỏ), token tuyệt đối,
  chi phí soạn/kiểm chứng giao thức, hay ablation từng thành phần
  (prompt, giám sát, cổng chặn, lập lịch, kiểm chứng tĩnh).

## Phát hiện

1. **+94,8 điểm, gấp 24,12 lần; thất bại bị cắt 98,85%:** thất bại
   95,9% → 1,1%, tỉ lệ 87,18 lần. Theo làm tròn một chữ số thập phân,
   tỉ lệ GCR nằm trong [23,82; 24,43] lần — hiệu ứng lớn tới mức làm
   tròn không đổi kết luận, nhưng chính độ lớn này khiến mẫu số càng
   cần được in: 4,1% khớp từ 2/49, 98,9% khớp từ 86/87, 22,6% khớp từ
   7/31 (macro-mean qua setting không phải tỉ lệ gộp nên không suy
   ngược được số trial).
2. **Macro-mean không chặn được setting tệ nhất nếu thiếu số setting:**
   với S setting trọng số bằng nhau, setting tệ nhất của cấu hình đầy
   đủ chỉ bị chặn dưới bởi 98,9%·S − (S−1)·100%: S=5 → ≥94,5%,
   S=10 → ≥89,0%, S=20 → ≥78,0%, S=50 → ≥45,0%, S=100 → không còn
   chặn. Ngược lại setting tốt nhất của skills-only có thể tới 41,0%
   nếu S=10. Abstract không in S, nên "98,9% khắp nơi" hay "một
   setting kéo tụt" đều không phân biệt được.
3. **Baseline ngoài tốt nhất vẫn thua ≥76,3 điểm** (98,9% so 22,6%,
   gấp 4,38 lần), và baseline đó gấp 5,51 lần skills-only — nhưng hai
   baseline còn lại không có số, nên trung bình của ba baseline chỉ
   biết ≤22,6%, không biết khoảng cách điển hình.
4. **Nhanh hơn 5,24 lần và ít token hơn 11,76 lần cùng lúc:** thời
   gian còn 19,07% (tiết kiệm đúng 202,0 giây), token/trial còn 8,5%.
   Token trên giây suy ra còn 44,57% — tức hệ không chỉ kết thúc sớm
   hơn mà còn sinh ít token hơn trên mỗi giây, gợi ý vòng lặp sửa lỗi/
   chờ đợi bị cắt chứ không chỉ tăng tốc. Đây là tỉ lệ suy từ hai
   trung bình có thể khác cách gộp (macro GCR vs mean thời gian/token),
   không phải số đo trực tiếp; token tuyệt đối không in nên 91,5% của
   bao nhiêu vẫn chưa biết.
5. **Chi phí mỗi lần thành công suy ra giảm ~284 lần (token) và ~127
   lần (thời gian):** token/thành công còn 0,35%, thời gian/thành công
   còn 0,79% nếu ghép tỉ lệ thành công gấp 24,12 lần với chi phí/trial.
   Cùng caveat cách gộp ở mục 4; chi phí soạn + kiểm chứng giao thức
   (một lần, khấu hao theo số trial) không được hạch toán trong
   abstract.
6. **"Loại bỏ vi phạm đã giao" là tuyên bố 0/không mẫu số:** cổng chặn
   trước khi giao theo thiết kế không cho vi phạm lọt ra, nên con số
   có ý nghĩa là số vi phạm bị chặn/thử lại và chi phí của chúng —
   abstract không in. Minh họa Wilson cho 0 vi phạm quan sát được:
   cận trên 95% là 7,13% ở 50 trial, 3,70% ở 100, 0,38% ở 1.000.
   Ablation từng thành phần cũng vắng: toàn bộ +94,8 điểm được gán cho
   "cấu hình đầy đủ" so skills-only, không tách đóng góp của kiểm
   chứng tĩnh, giám sát, cổng chặn hay lập lịch.

## Chạy

```bash
python3 benchmark.py          # in 6 bảng census
python3 -m unittest -v        # 14 test
```

## English summary

Arithmetic census of the ProtoGuard abstract (arXiv:2612.48936):
macro-averaged goal completion 4.1% (skills-only) → 98.9% (full),
best of three external workflow baselines 22.6%, mean runtime
249.6 s → 47.6 s, runtime tokens per trial −91.5%. Findings: failure
is cut 98.85% (87.2×); the macro-mean cannot bound the worst setting
without the unprinted number of settings (≥89% at 10 settings, ≥45%
at 50); implied tokens/second fall to 44.6%, so the system is not
merely finishing sooner; implied cost per success falls ~284×
(tokens) and ~127× (time), modulo aggregation caveats; "eliminates
delivered violations" ships without the blocked-violation count or
any per-component ablation. Exact `Fraction` arithmetic, standard
library only.
