# Knights Properties 網站重新設計概念

UX CIRCLES 為 Knights Lettings & Property Sales（倫敦 Nine Elms，Thames City）製作的**非官方**重新設計概念網站。
每頁頂部都有「Concept / 概念」橫條及官方網站連結，所有頁面設定 `noindex, nofollow`，`robots.txt` 禁止搜尋引擎收錄。

- 網址：https://uxcircles.github.io/knightsproperties/
- 官方網站：https://www.knightsproperties.co.uk/

## 語言與頁面

| 語言 | 路徑 |
|---|---|
| English | `/` |
| 简体中文（普通話客戶、微信用戶） | `/sc/` |
| 繁體中文（香港用語） | `/zh/` |

每種語言各有：首頁 `index.html`、賣樓 `selling.html`、業主 `landlords.html`、租客 `tenants.html`、關於 `about.html`、聯絡 `contact.html`。另有 `404.html`。

## 如何修改

所有頁面由 `_build/pages.py` 產生，內容以 `L(英文, 簡體[, 繁體])` 並排寫在同一處。繁體留空時會用內附的 OpenCC（`_build/vendor/opencc`，Apache-2.0）由簡體轉成香港繁體，再換成香港物業用語（睇樓、物業）。

```bash
python3 _build/pages.py     # 重新產生全部 HTML
python3 _build/fonts.py     # 修改中文字後，重新子集化 Noto Sans SC / TC
```

修改 CSS 或 JS 後，把 `_build/pages.py` 裡的 `V` 加一，避免手機讀到舊檔。

- 樣式：`assets/css/site.css`（顏色在 `:root`）
- 收費計算機、選單、微信複製、表單：`assets/js/site.js`
- 地圖：`assets/js/map.js`（MapLibre GL JS + OpenFreeMap，顏色在檔案頂部的 `C`）；步行路線來自 routing.openstreetmap.de，存於 `_build/route-*.json`
- 字型全部自行託管：Roboto Slab、Onest、DM Mono、Noto Sans SC/TC（子集）

表單沒有後端：在瀏覽器驗證後，開啟已填好內容的電郵（收件人 info@knightsproperties.co.uk），網站不儲存任何資料。

## 設計概念

- **標誌元素**：Knights 標誌裡的金箔圓盤和三間屋頂。用在頁首標誌、favicon、地圖圖釘、每段之間的屋頂分隔線及 404 頁。
- **首屏類型**：`tool-first`。Knights 最有力的賣點是收費（固定 £1,100 + VAT，或 1.5% 不成交不收費），所以首屏就是收費計算機：輸入叫價即見兩個方案的費用，也可以輸入其他中介的百分比作比較；切換到「出租」可計算三種出租服務的佣金（自動套用最低佣金）。手機上不用捲動就能使用。
- **字型**：Roboto Slab（與 Knights 標誌上的字樣相近）作標題；Onest 作內文；DM Mono 用於金額和電話，像收據上的數字；中文用 Noto Sans SC / TC。
- **顏色**：夜黑 `#141215` 取自 Knights 自己拍的巴特西發電站夜景；金 `#d89329` 取自標誌的金箔；紙色 `#f6f1e8` 像印刷的售樓說明書。
- **標題**：Sell your home for a fixed £1,100 + VAT ／ 卖房，固定收费 £1,100 + VAT ／ 賣樓，固定收費 £1,100 + VAT
- **與同業概念網站的分別**：JoyHome 用深藍＋金、split 版面；Withyou 用紅磚色＋Fraunces；UKPM 用青綠＋Outfit。這次改用黑金、首屏是工具而不是照片，字型組合也全新。

## 資料來源

全部取自官方網站（2026 年 12 月 7 日讀取）：首頁、sell-your-property.htm、landlords.htm、tenants.htm、about-us.htm、why-use-us.htm、franchise.htm、FormUserDefinable.aspx（律師轉名）、contact.aspx。

- 電話 03333 444 994、電郵 info@knightsproperties.co.uk、微信 Jimmy_KP、地址 Thames City, 8 Carnation Way, London SW8 5FS
- PRS 會員編號 PRS038529、CMP 會員編號 CMP011744
- 兩張巴特西發電站照片取自官方網站（Image01.jpg、image-langsupport.jpg）。網站沒有使用圖庫照片，也沒有任何員工照片。
- 步行時間（Nine Elms 站 5 分鐘、Vauxhall 站 8 分鐘）由 OpenStreetMap 步行路線計算，以 Carnation Way 為終點。

## 需要 Knights 確認的地方

1. **方案二 1.5% 是否另加 VAT**：官方網站沒有說明，計算機同時顯示兩個數字。
2. **續約收費矛盾**：業主頁一方面說「每次續約都要再付佣金」，另一方面又列出固定續約費（£120 / £180 含 VAT）；全權管理續約例子寫 13.2%，與 14.4% 不符。網站上已加註說明。
3. **出租例子**：官方網站的例子寫「10% of the annual rent, so the fee will be £1,200」，但同時說最低佣金是 £1,440（含 VAT），容易令人混淆。概念網站一律以含 VAT 金額顯示。
4. **《租客權利法》（Renters' Rights Act）**：2026 年 5 月 1 日起，英格蘭大部分私人租約已改為 assured periodic tenancy，沒有固定租期。官方租客頁仍寫 Assured Shorthold Tenancy 和「提前終止」，概念網站已加註，需要 Knights 更新內容。
5. **押金保障計劃**：官方網站一處寫 Deposit Protection Service，另一處寫 Tenancy Deposit Scheme，概念網站寫「政府認可的押金保障計劃」。
6. **會員證書**：官方網站選單連結的 CMP 證書已於 2025 年 5 月 10 日到期，PRS 證書已於 2025 年 3 月 13 日到期。概念網站只顯示會員編號，沒有連到舊證書。
7. 私隱政策沿用官方網站的 PDF（2023 年 10 月版）。
