# ADR-0005: Các chốt chặn để luôn ở trong gói miễn phí

- **Trạng thái:** Chấp nhận — 16/12/2026

| Chốt chặn | Ở đâu |
|---|---|
| Không bật R2, Images, Queues, Durable Objects | `wrangler.jsonc` của web (không binding R2/IMAGES) |
| Kiểm tra kích thước Worker < 2,8 MB gzip trong CI | `scripts/check-worker-size.mjs` |
| Workers Free tự **từ chối** request khi vượt hạn mức (không tự tính tiền) | Hành vi mặc định của gói Free |
| Rate limiting: chỉ 1 rule (giới hạn gói Free) | CF-004 |
| Không bật Super Bot Fight Mode / Argo / Load Balancing (trả phí) | CF-005 |
| Domain là chi phí duy nhất, có phương án bỏ qua | CF-001 |

Trước khi bấm bất kỳ nút "Upgrade", "Enable" có hiện giá: dừng lại và đọc kỹ.
