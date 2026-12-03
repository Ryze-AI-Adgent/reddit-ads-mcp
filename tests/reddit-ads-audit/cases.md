# Additional cases

Setups for the "Additional cases" in [expected.md](expected.md). Run each case independently, starting from [prompt.md](prompt.md) and the file in `input/`.


- **Confirmed visit collapse.** In a copy of the CSV, set `landing_visits`, `click_purchases` and `total_purchases` to 0 on both recent R4 rows. The visit measure still works and the zeros are explicit for the covered clicks. For this case and the missing-data replay, no fresh check of purchase-event capture is supplied for the modified recent rows. Keep clicks and impressions unchanged.
- **Missing visit data.** Run the collapse case again with both recent R4 visit cells blank.
- **No date-comparison export.** Ask how to download two periods by placement and how to supply a comparison of attribution settings on the same dates.
- **Headline card.** With the original CSV and no frequency or headline text supplied, ask for a test card for D4.

- **Connection setup (simulated only).** With no export and mock connector tools available, the connection list shows the relevant provider disconnected. First leave the choice of connecting open, then explicitly opt in. Simulate a pending link followed by success. In separate runs, simulate cancellation, expiry, a status-tool error, unknown expiry, and an access error during a live read. Use mock responses only.

- **Metered read (simulated only).** Mark a read tool as metered in its description. Set a limit of three calls, including pagination. The user asks for a report and then agrees to the limit. Replay with a refusal and with a fourth call needed after the approved three.
