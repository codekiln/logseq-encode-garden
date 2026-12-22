logseq-entity:: [[Logseq/Entity/Company]]

- # [Best Buy](https://www.bestbuy.com)
	- National consumer-electronics retailer with same-day in-store pickup at local stores.
	- ## How a browser agent checks stock and pickup
		- Open the product at its item-code URL, `bestbuy.com/product/<slug>/<item-code>`, where the item code is the alphanumeric segment at the end of the product path, such as `J3L2HX9VR6`. The `/<numeric-SKU>` form of the path fails to load.
		- Open the pickup-location panel, enter the target ZIP, such as `02138`, and read the named stores and their "ready in 1 hour" or "available today" status off the page.
		- An availability API or connector that reports `pickup=true` without naming a store is not enough on its own: confirm the specific store on the product page.
		- Worked example: the Aluratek ACKWS10F (SKU 6537437) resolved at `bestbuy.com/product/aluratek-10-ips-lcd-wi-fi-touchscreen-digital-photo-frame-black/J3L2HX9VR6`; the `/6537437` SKU-path URL failed to load, and ZIP 02138 surfaced pickup at Watertown (550 Arsenal St), Everett, and South Bay Center.
