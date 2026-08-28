# Figure 1 isolated reproduction audit

The frozen script was copied to a fresh system-temporary staging tree and run with Python 3.11.9, matplotlib 3.11.0, and numpy 2.4.6. The staging tree is outside both manuscript trees and is not a release artifact.

| Output | Result |
|---|---|
| script | byte-identical, SHA-256 `697B4851A34DD614E539F61011C3D47542F9CFAB2D865388215441097686BC33` |
| CSV | byte-identical, SHA-256 `8424A385E5188AA79D143FE54445085980976AC72C97E4E96EDA1787B14CEBB9` |
| PNG | byte-identical, SHA-256 `5B84AE2D6CD5707C5F3FC934971935C86D3BC3E7C234E7524916F9105B45172D` |
| PDF | raw bytes differ only through creation metadata; 144-dpi raster SHA-256 is identical: `B52B2EFFBF9CC4EB09A0F7726E1A2F315BFA09850C83D79DD88E51E59BEE797A` |
| SVG | raw timestamp/generated IDs differ; after normalizing only those fields, both SHA-256 values are `FD9A582951C8D1C8099088ACC186D0947531A23B8C16CDB4BBED3D8602CC357F` |

No scientific data, curve, label, formula, or geometry difference was observed. The manuscript path statement is correct; the earlier blind-package omission was a whitelist choice, not a source defect.

