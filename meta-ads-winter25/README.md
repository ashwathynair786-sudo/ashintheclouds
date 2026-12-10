# AGAPI Winter Sale: Meta ads (25% off / WINTER25)

There are 10 ads. Each has 4 files:

| File | Size | Use |
|---|---|---|
| `_1-1.jpg` | 1200×1200 | Feed (square) |
| `_4-5.jpg` | 1440×1800 | Feed (portrait, recommended) |
| `_9-16.jpg` | 1080×1920 | Stories / Reels static |
| `_9-16_video.mp4` | 1080×1920, 6s | Stories / Reels motion: slow push-in, copy fades in |

The full outfit and the model's head stay in frame in every size. Where a square or 4:5 frame is wider than the photo, the plain studio backdrop is extended at the sides instead of cropping the outfit.

## Ads and products

Each product below was checked against the live catalog on agapiclothing.com.

| # | Overlay copy | Offer | Product (store listing) | Price | Link |
|---|---|---|---|---|---|
| 01 | Last Chance Before the New Year | **Code WINTER25** | Black Georgette Saree with Gold Motifs | $159 | agapiclothing.com/products/black-saree |
| 02 | Now or Never: 25% Off Sitewide | 25% off | Dusty Green Mul Chanderi Saree | $199 | agapiclothing.com/products/dusty-green-saree |
| 03 | Dress for Every Celebration | **Code WINTER25** | Teal Green Chiffon Embroidered Kurti Set | $229 | agapiclothing.com/products/teal-green-embroidered-kurti-set |
| 04 | Your Holiday Look, 25% Off | 25% off | Neel Blue Full-Sleeve Blouse Saree | $199 | agapiclothing.com/products/neel-blue-full-sleeve-blouse-saree |
| 05 | Ready to Ship from Dallas | **Code WINTER25** | Pista Green Silk Sharara Suit | $179 | agapiclothing.com/products/pista-green-sharara-suit |
| 06 | Once It's Gone, It's Gone | 25% off | Lavender Crepe & Sufi Silk Fusion Kurti Suit | $139 | agapiclothing.com/products/lavendar-fusion-kurti-suit |
| 07 | Wedding Season Ready. 25% Off. | 25% off | Pink Chiffon Handwork Lehenga | $179 | agapiclothing.com/products/pink-handwork-lehenga |
| 08 | The Celebration Edit. 25% Off Everything. | 25% off | Light Pink Tabby Silk Saree + Off White Silk Saree with Floral Embroidery | $199 / $229 | agapiclothing.com/products/light-pink-saree · /products/off-white-saree |
| 09 | 25% Off. While Stock Lasts. | **Code WINTER25** | Mint Shaded Tabby Silk Gharara Suit | $139 | agapiclothing.com/products/mint-shaded-gharara-suit |
| 10 | Tap to Shop. 25% Off Today. | **Code WINTER25** | Powder Blue Kurti Suit | $169 | agapiclothing.com/products/powder-blue-kurti-set |

Each ad folder has a `product.txt` with the product name and destination URL.

Photos come from AGAPI's shared Drive shoot folders. Fonts are Bodoni Moda, DM Mono and Jost (Google Fonts, OFL).
To change the copy, images or crops, edit `ADS` in `_source/make_ads.py`, then run `python3 make_ads.py <photos_dir> <fonts_dir> <out_dir> video`.
