"""Price and buying guides: content for high-volume product searches.

Price guides deliberately carry no rupee figures. They explain what sets the
price, state Trinity Buildmart's best-price position on genuine branded
products, and compare lifetime cost against cheap unbranded imports.
Edit here, then run seo/build_location_pages.py.
"""

PHONE = "+91 7034911555"


def value_section(product, brand, cheap_failure):
    """The 'cheapest quote vs cheapest floor' block used on every price guide."""
    return {
        "h": f"Why the cheapest {product} quote costs more in the long run",
        "paras": [
            f"Cheap non-branded and Chinese {product} can cut the first bill, but it usually starts to fail after 2 to 3 years: {cheap_failure}. "
            "Then you pay again for repairs, replacement and the labour to rip out and relay. Genuine branded products carry a manufacturer warranty "
            "and typically last 10 years or more, so the cost per year of use ends up lower.",
            f"Trinity Buildmart offers the best price per sq ft on genuine {brand} in Kerala. Send us your area on WhatsApp and compare our quote "
            "with any other quote for the same branded product.",
        ],
        "table": {
            "caption": f"Genuine {brand} vs cheap unbranded {product}",
            "head": ["", f"Genuine {brand}", "Cheap unbranded import"],
            "rows": [
                ["First cost", "Higher per sq ft", "Lower per sq ft"],
                ["When problems start", "Typically 10+ years of service", "Often after 2 to 3 years"],
                ["Warranty", "Manufacturer warranty", "Usually none you can claim"],
                ["Maintenance", "Low", "Rising repairs and early replacement"],
                ["Bill", "GST invoice from an authorised reseller", "Often no traceable source"],
            ],
        },
    }


GUIDES = [
    # ------------------------------------------------------------------ price guides
    {
        "slug": "spc-flooring-price-kerala",
        "kind": "price",
        "cat": "spc",
        "title": "SPC Flooring Price per Sq Ft in Kerala | Trinity Buildmart",
        "desc": "What decides SPC flooring price per sq ft in Kerala: thickness, wear layer, brand and laying. Best price on genuine VOX SPC. Get a WhatsApp quote.",
        "h1": "SPC Flooring Price per Sq Ft in Kerala",
        "kicker": "Price guide &bull; SPC &amp; vinyl flooring",
        "answer": [
            "SPC flooring price in Kerala is quoted per sq ft and depends on five things: total plank thickness, wear-layer thickness, whether an underlay is attached, the design and laying pattern, and the brand. Installation, skirting and beading are added on top. Trinity Buildmart offers the best price per sq ft on genuine VOX SPC flooring, with a GST invoice and manufacturer warranty.",
        ],
        "sections": [
            {
                "h": "What SPC flooring is",
                "paras": [
                    "SPC (stone plastic composite) flooring is a rigid-core click floor made from limestone powder and PVC, with a printed design layer and a clear wear layer on top. Because the core does not swell with water, SPC is often searched as waterproof flooring, vinyl flooring or PVC flooring. It suits Kerala's humid ground floors, kitchens and apartments.",
                ],
            },
            {
                "h": "What sets the price per sq ft",
                "bullets": [
                    "<strong>Total thickness.</strong> Thicker rigid cores feel more solid underfoot and bridge small floor dips better.",
                    "<strong>Wear layer.</strong> The clear top layer takes the scratches. A thicker wear layer costs more and lasts longer in busy homes, shops and offices.",
                    "<strong>Attached underlay.</strong> Planks with a pre-attached acoustic underlay cost more but save a separate underlay and reduce footstep noise.",
                    "<strong>Design and pattern.</strong> Herringbone and wide-plank designs cost more, and take longer to lay, than standard planks.",
                    "<strong>Brand.</strong> Genuine VOX SPC comes from VOX, a European manufacturer, with a manufacturer warranty. Unbranded imports are cheaper because there is no maker standing behind them.",
                    "<strong>Laying and finishing.</strong> Labour, skirting, door beading and any floor levelling are quoted separately. Floor levelling is needed only if the existing base is uneven.",
                ],
            },
            {
                "h": "How to get an exact SPC flooring quote",
                "paras": [
                    f"Send the room sizes or floor plan, a photo of the existing floor and your town on WhatsApp to {PHONE}. We will reply with a written quote for VOX SPC flooring, including laying and skirting if you need them, with GST billing. We supply Kochi, Ernakulam, Kottayam, Thiruvalla and the towns between.",
                ],
            },
        ],
        "value": ("SPC flooring", "VOX SPC flooring", "planks warp, joints open up, and the printed design wears through"),
        "faqs": [
            ("Is SPC flooring cheaper than tiles in Kerala?",
             "It depends on the tile and the SPC grade. SPC often saves on labour and time because it clicks together over an existing level floor without breaking out old tiles. Send your area on WhatsApp for a like-for-like comparison."),
            ("Can SPC flooring be laid over existing tiles?",
             "Yes, if the tiled floor is level and firmly bonded. SPC is laid as a floating floor, so in most renovations the old tiles stay in place."),
            ("Is SPC flooring waterproof?",
             "The SPC core is waterproof and does not swell when it gets wet, which is why it suits kitchens and humid ground floors. Standing water should still be wiped up, and it is not meant for shower floors."),
        ],
        "related": [("/vox-kerala", "VOX SPC flooring range"), ("/spc-vs-laminate-flooring", "SPC vs laminate flooring"), ("/best-flooring-for-kerala-homes", "Best flooring for Kerala homes")],
        "keywords": ["SPC flooring price Kerala", "SPC flooring price per sq ft", "vinyl flooring price Kerala", "PVC flooring price", "waterproof flooring price"],
    },
    {
        "slug": "laminate-flooring-price-kerala",
        "kind": "price",
        "cat": "laminate",
        "title": "Laminate Flooring Price in Kerala | Trinity Buildmart",
        "desc": "What decides laminate and wooden flooring price per sq ft in Kerala: AC rating, thickness, water protection, pattern. Best price on genuine Quick-Step.",
        "h1": "Laminate &amp; Wooden Flooring Price in Kerala",
        "kicker": "Price guide &bull; Laminate flooring",
        "answer": [
            "Laminate flooring price in Kerala is quoted per sq ft and depends mainly on the wear rating (AC class), plank thickness, edge and water protection, the design and laying pattern, and the brand. Underlay, laying, skirting and beading are added on top. Trinity Buildmart offers the best price per sq ft on genuine Quick-Step Belgian laminate flooring.",
        ],
        "sections": [
            {
                "h": "What laminate flooring is",
                "paras": [
                    "Laminate flooring is a click-together floor with a high-density fibreboard (HDF) core, a photographic wood design and a hard, clear top layer. It is often searched as wooden flooring because it gives a warm, wood-like look at a lower cost than solid or engineered wood. Laminate suits bedrooms, living rooms and offices that stay dry.",
                ],
            },
            {
                "h": "What sets the price per sq ft",
                "bullets": [
                    "<strong>AC rating.</strong> The abrasion class (AC3, AC4, AC5) shows how much wear the surface takes. Higher ratings cost more and suit busy homes and offices.",
                    "<strong>Thickness.</strong> 8 mm is standard. Thicker planks feel more solid and quieter underfoot.",
                    "<strong>Water protection.</strong> Quick-Step HydroSeal treats the plank edges so spills stay on the surface. Unprotected edges are where cheap laminate swells first.",
                    "<strong>Design and pattern.</strong> Herringbone, wide planks and realistic textured finishes cost more than standard planks.",
                    "<strong>Brand.</strong> Genuine Quick-Step uses the patented glue-free Uniclic joint and 10x Scratch Guard surface, and comes with manufacturer warranty.",
                    "<strong>Underlay and finishing.</strong> Underlay, labour, skirting and door profiles are quoted separately.",
                ],
            },
            {
                "h": "How to get an exact laminate flooring quote",
                "paras": [
                    f"Send your room sizes, the rooms where the floor will go and your town on WhatsApp to {PHONE}. We will reply with a written Quick-Step quote with GST billing, and suggest SPC instead for any room where water is a risk.",
                ],
            },
        ],
        "value": ("laminate flooring", "Quick-Step laminate flooring", "edges swell with humidity, joints lift, and the surface scratches through"),
        "faqs": [
            ("Is laminate flooring suitable for Kerala?",
             "Yes, in rooms that stay dry, such as bedrooms, living rooms and upstairs floors. For kitchens and ground floors that see water or damp, SPC flooring is the safer choice."),
            ("What is the difference between laminate and wooden flooring?",
             "Solid wood flooring is real timber throughout. Laminate has a fibreboard core with a printed wood design and a hard protective top layer, so it costs less and resists scratches better, but it cannot be sanded and refinished."),
            ("Which Quick-Step collections do you supply?",
             "We supply Quick-Step laminate including Capture Brushed Oak Natural (SIG4763) and Impressive Design Herringbone, with HydroSeal and 10x Scratch Guard. Ask on WhatsApp for current stock and samples."),
        ],
        "related": [("/quick-step-laminate", "Quick-Step laminate range"), ("/spc-vs-laminate-flooring", "SPC vs laminate flooring"), ("/spc-flooring-price-kerala", "SPC flooring price guide")],
        "keywords": ["laminate flooring price Kerala", "laminate flooring price per sq ft", "wooden flooring price Kerala", "Quick-Step laminate price", "wooden flooring Kochi"],
    },
    {
        "slug": "wpc-decking-price-kerala",
        "kind": "price",
        "cat": "decking",
        "title": "WPC Decking Price per Sq Ft in Kerala | Trinity Buildmart",
        "desc": "What decides WPC and wooden decking price per sq ft in Kerala: board type, capping, frame and finish. Best price on genuine branded decking. Get a quote.",
        "h1": "WPC &amp; Wooden Decking Price per Sq Ft in Kerala",
        "kicker": "Price guide &bull; Outdoor decking",
        "answer": [
            "WPC decking price in Kerala is quoted per sq ft and depends on the board type (hollow or solid), whether the board is co-extruded (capped), board thickness and finish, and the sub-frame and fixings underneath. The frame is often a large share of the total, so always compare quotes that include it. Trinity Buildmart offers the best price per sq ft on genuine branded WPC and natural wood decking.",
        ],
        "sections": [
            {
                "h": "What WPC decking is",
                "paras": [
                    "WPC (wood-plastic composite) decking is an outdoor board made from wood fibre and plastic. Co-extruded boards add a protective outer cap that resists stains, moisture and fading. WPC is termite-proof, splinter-free and needs no annual polishing, which is why it is used for pool decks, terraces, sit-outs and resort walkways in Kerala.",
                ],
            },
            {
                "h": "What sets the price per sq ft",
                "bullets": [
                    "<strong>Hollow or solid board.</strong> Solid boards are heavier and stronger and cost more. Hollow boards are lighter and cost less.",
                    "<strong>Co-extrusion.</strong> Capped (co-extruded) boards resist staining and fading far better than uncapped boards and cost more.",
                    "<strong>Thickness and profile.</strong> Thicker boards span further between joists. Anti-slip grooves matter around pools.",
                    "<strong>Sub-frame.</strong> Joists, supports and fixings can add significantly to the total. Drainage gaps are needed so water runs off.",
                    "<strong>Hidden clips or face fixing.</strong> Hidden clip systems give a cleaner finish and cost a little more.",
                    "<strong>Natural wood instead.</strong> Kiln-dried hardwood decking has real grain and a cooler surface, and needs regular oiling.",
                ],
            },
            {
                "h": "How to get an exact decking quote",
                "paras": [
                    f"Send the deck size, photos of the area (terrace, pool surround, sit-out or garden) and your town on WhatsApp to {PHONE}. We will quote WPC or natural wood decking with the frame included, so you can compare like for like.",
                ],
            },
        ],
        "value": ("WPC decking", "branded WPC and wood decking", "boards fade, swell, crack or sag between joists"),
        "faqs": [
            ("Is WPC decking good for Kerala's rain?",
             "Yes. Co-extruded WPC does not rot or attract termites and handles monsoon rain well, as long as the frame underneath has drainage gaps so water can run off."),
            ("Does WPC decking get hot in the sun?",
             "Yes. WPC can feel hotter than natural wood in direct afternoon sun. Lighter colours and partial shade reduce the heat."),
            ("Is WPC decking cheaper than wooden decking?",
             "Not always at the start, but WPC saves on yearly polishing and repairs, so it often costs less over the life of the deck."),
        ],
        "related": [("/decking", "Natural wood and WPC decking"), ("/best-flooring-for-kerala-homes", "Best flooring for Kerala homes"), ("/glass-railing-price-kerala", "Glass railing price guide")],
        "keywords": ["WPC decking price per sq ft", "WPC decking price Kerala", "wooden decking price Kerala", "pool deck flooring price", "outdoor decking Kerala"],
    },
    {
        "slug": "fluted-wall-panel-price-kerala",
        "kind": "price",
        "cat": "walls",
        "title": "Fluted Wall Panel Price in Kerala | Trinity Buildmart",
        "desc": "What decides fluted wall panel and slat panel price in Kerala: material, profile, size and fixing. Best price on genuine VOX Linerio panels. Get a quote.",
        "h1": "Fluted &amp; Slat Wall Panel Price in Kerala",
        "kicker": "Price guide &bull; Wall panels",
        "answer": [
            "Fluted wall panel price in Kerala depends on the panel material, the slat profile and depth, panel size and the fixing method, plus trims and labour. Moisture behaviour matters as much as the price here: MDF panels can swell in Kerala's humidity. Trinity Buildmart offers the best price per sq ft on genuine VOX Linerio slat panels and Kerradeco wall panels.",
        ],
        "sections": [
            {
                "h": "What fluted and slat wall panels are",
                "paras": [
                    "Fluted (or slat) wall panels are decorative panels with evenly spaced vertical grooves or raised slats. They are used for TV walls, living-room feature walls, headboards, reception counters and shopfronts. VOX Linerio is a slat wall panel in S-Line, M-Line and L-Line profiles, which differ in slat width and depth.",
                ],
            },
            {
                "h": "What sets the price",
                "bullets": [
                    "<strong>Material.</strong> VOX Linerio slats are made from polystyrene and are waterproof, so they suit humid rooms and even bathrooms. MDF panels cost less but can swell in damp rooms unless well sealed.",
                    "<strong>Profile.</strong> Deeper, wider slats use more material and cost more than shallow flutes.",
                    "<strong>Size and area.</strong> Panels are sold per piece. The wall area, height and cut-outs decide how many you need.",
                    "<strong>Fixing.</strong> Linerio panels are fixed with adhesive, which keeps labour low on a flat wall. Uneven walls may need preparation first.",
                    "<strong>Finishing.</strong> End caps, corner trims and lighting channels are extra.",
                ],
            },
            {
                "h": "How to get an exact wall panel quote",
                "paras": [
                    f"Send the wall width and height, a photo of the wall and your town on WhatsApp to {PHONE}. We will suggest a Linerio profile and send a written quote with GST billing.",
                ],
            },
        ],
        "value": ("wall panels", "VOX wall panels", "panels fade, swell, warp or come away from the wall"),
        "faqs": [
            ("Are fluted panels good for humid Kerala homes?",
             "VOX Linerio panels are made from waterproof polystyrene, so they handle Kerala's humidity well. MDF fluted panels are cheaper but can swell in damp rooms, so they are better kept to air-conditioned spaces."),
            ("What is the difference between VOX Linerio S-Line, M-Line and L-Line?",
             "They differ in slat width and depth. S-Line is the finest, L-Line the boldest. The right one depends on the wall size and viewing distance."),
            ("Can wall panels go on a ceiling?",
             "Yes. VOX Linerio slats can be fixed on walls or ceilings, vertically, horizontally or on a slant. For exterior ceilings and roof overhangs, VOX Infratop soffit panels are designed for the job."),
        ],
        "related": [("/vox-kerala", "VOX wall panels and ceilings"), ("/best-flooring-for-kerala-homes", "Best flooring for Kerala homes"), ("/spc-flooring-price-kerala", "SPC flooring price guide")],
        "keywords": ["fluted wall panel price Kerala", "fluted panel price", "wall panel price Kerala", "PVC wall panel price", "slat wall panel Kochi"],
    },
    {
        "slug": "glass-railing-price-kerala",
        "kind": "price",
        "cat": "glass",
        "title": "Glass Railing Price per Sq Ft in Kerala | Trinity Buildmart",
        "desc": "What decides balcony and staircase glass railing price in Kerala: glass type, thickness, SS 304 or 316 fittings. Best price on Saint-Gobain glass.",
        "h1": "Glass Railing Price per Sq Ft in Kerala",
        "kicker": "Price guide &bull; Glass railings",
        "answer": [
            "Glass railing price in Kerala is quoted per sq ft or per running ft and depends on the glass (toughened or laminated), its thickness, the fittings (SS 304 or SS 316, spigots, U-channel or patch fittings), any top handrail, and whether it is a balcony or a staircase. Trinity Buildmart offers the best price per sq ft on genuine Saint-Gobain glass railings.",
        ],
        "sections": [
            {
                "h": "What sets the price",
                "bullets": [
                    "<strong>Toughened or laminated glass.</strong> Laminated toughened glass costs more because an interlayer holds the pieces in place if the glass breaks. It is the safer choice for balconies.",
                    "<strong>Thickness.</strong> Thicker glass is stiffer and costs more. The right thickness depends on height, span and fixing system.",
                    "<strong>Fittings grade.</strong> SS 316 resists salt-air corrosion better than SS 304 and costs more. It is worth it near the coast.",
                    "<strong>Fixing system.</strong> Frameless U-channel, spigots and patch fittings each differ in cost and look.",
                    "<strong>Top rail.</strong> A stainless steel or wooden handrail on top adds cost and stiffness.",
                    "<strong>Staircase work.</strong> Raked stair panels need more precise measurement and cutting than straight balcony runs.",
                ],
            },
            {
                "h": "Why measurement comes first",
                "paras": [
                    "Toughened glass cannot be cut or drilled after toughening, so every size and hole is fixed at site measurement before the glass is ordered. A quote without measurement is only an estimate.",
                ],
            },
            {
                "h": "How to get an exact railing quote",
                "paras": [
                    f"Send the railing length and height, photos of the balcony or staircase and your town on WhatsApp to {PHONE}. We will send an estimate and arrange measurement for the final quote.",
                ],
            },
        ],
        "value": ("glass railings", "Saint-Gobain glass and SS fittings", "fittings rust, stain and loosen, and unbranded glass may not meet safety expectations"),
        "faqs": [
            ("Which glass is best for a balcony railing?",
             "Laminated toughened safety glass is the usual choice. If the glass breaks, the interlayer holds the pieces in place."),
            ("Should I choose SS 304 or SS 316 fittings?",
             "Near the coast, SS 316 is worth the extra cost because its molybdenum content gives better resistance to salt-air corrosion than SS 304."),
            ("Is glass railing priced per sq ft or running ft?",
             "Both are used in Kerala. Per sq ft is common for the glass, and per running ft is common when fittings and handrail are included. Compare quotes on the same basis."),
        ],
        "related": [("/glass-solutions", "Saint-Gobain glass solutions"), ("/toughened-vs-laminated-glass-railing", "Toughened vs laminated glass railing"), ("/shower-cubicle-price-kerala", "Shower cubicle price guide")],
        "keywords": ["glass railing price per sq ft Kerala", "balcony glass railing price", "staircase glass railing Kochi", "toughened glass railing price", "SS glass railing Kerala"],
    },
    {
        "slug": "shower-cubicle-price-kerala",
        "kind": "price",
        "cat": "glass",
        "title": "Shower Cubicle Price in Kerala | Trinity Buildmart",
        "desc": "What decides glass shower cubicle and shower partition price in Kerala: glass thickness, hinged or sliding, hardware, size. Best price on Saint-Gobain glass.",
        "h1": "Glass Shower Cubicle Price in Kerala",
        "kicker": "Price guide &bull; Shower cubicles",
        "answer": [
            "Glass shower cubicle price in Kerala depends on the glass thickness, the layout (single fixed panel, hinged door or sliding), the hardware grade, the size and any coating or tint. Trinity Buildmart supplies frameless shower cubicles in 10 mm and 12 mm toughened glass, at the best price per sq ft on genuine Saint-Gobain glass.",
        ],
        "sections": [
            {
                "h": "What sets the price",
                "bullets": [
                    "<strong>Layout.</strong> A single fixed panel (walk-in partition) costs least, a hinged door more, and a sliding enclosure more again because of its track hardware.",
                    "<strong>Glass thickness.</strong> 10 mm and 12 mm toughened glass give a solid, frameless look. Thicker glass costs more.",
                    "<strong>Hardware.</strong> Hinges, handles, clamps and stabiliser bars in good stainless steel or brass cost more but do not rust in a wet bathroom.",
                    "<strong>Size and shape.</strong> Corner, L-shaped and full-width enclosures need more glass than a single panel.",
                    "<strong>Finish.</strong> Frosted, tinted or easy-clean coated glass adds cost.",
                ],
            },
            {
                "h": "Measurement before ordering",
                "paras": [
                    "Toughened glass cannot be cut after toughening, so the bathroom is measured after the wall and floor tiles are finished. Plan the cubicle before tiling so the floor slope and drain sit inside the shower area.",
                ],
            },
            {
                "h": "How to get an exact shower cubicle quote",
                "paras": [
                    f"Send the shower area size, a photo of the bathroom and your town on WhatsApp to {PHONE}. We will send an estimate and confirm the final price after measurement.",
                ],
            },
        ],
        "value": ("shower cubicles", "Saint-Gobain glass and quality hardware", "hinges rust, doors sag and seals leak"),
        "faqs": [
            ("What thickness of glass is used for shower cubicles?",
             "Trinity Buildmart supplies frameless shower cubicles in 10 mm and 12 mm toughened glass."),
            ("Hinged or sliding shower door: which is better?",
             "A hinged door gives the cleanest frameless look but needs swing space. A sliding door suits narrow bathrooms where a door cannot open outwards."),
            ("When should the shower cubicle be measured?",
             "After the wall and floor tiles are finished, because toughened glass cannot be cut once it is made."),
        ],
        "related": [("/glass-solutions", "Saint-Gobain glass solutions"), ("/glass-railing-price-kerala", "Glass railing price guide"), ("/toughened-vs-laminated-glass-railing", "Toughened vs laminated glass")],
        "keywords": ["shower cubicle price Kerala", "glass shower cubicle Kochi", "shower partition price", "bathroom glass partition Kerala", "shower enclosure price"],
    },
    # ------------------------------------------------------------------ buying guides
    {
        "slug": "spc-vs-laminate-flooring",
        "kind": "guide",
        "cat": "spc",
        "title": "SPC vs Laminate Flooring in Kerala | Trinity Buildmart",
        "desc": "SPC vs laminate flooring for Kerala homes: water resistance, feel, durability and where each works best. Advice from the official VOX and Quick-Step dealer.",
        "h1": "SPC vs Laminate Flooring: Which Is Better for Kerala?",
        "kicker": "Buying guide &bull; Flooring",
        "answer": [
            "SPC flooring is better for rooms that get wet or damp, such as kitchens, utility areas and ground floors, because its stone-plastic core does not swell with water. Laminate flooring is better for dry rooms such as bedrooms and living rooms, where its warmer, more wood-like feel matters. Many Kerala homes use both: SPC downstairs and in the kitchen, laminate upstairs.",
        ],
        "sections": [
            {
                "h": "SPC vs laminate at a glance",
                "table": {
                    "caption": "SPC vs laminate flooring",
                    "head": ["", "SPC flooring", "Laminate flooring"],
                    "rows": [
                        ["Core", "Limestone and PVC (stone plastic composite)", "High-density fibreboard (HDF)"],
                        ["Water", "Core does not swell when wet", "Core can swell if water gets into the joints"],
                        ["Feel", "Firm, slightly cooler", "Warmer, more like real wood"],
                        ["Scratches", "Protected by a clear wear layer", "Very hard surface (Quick-Step 10x Scratch Guard)"],
                        ["Best rooms", "Kitchens, ground floors, shops", "Bedrooms, living rooms, offices"],
                        ["Brand we supply", "VOX SPC", "Quick-Step"],
                    ],
                },
            },
            {
                "h": "When to choose SPC",
                "paras": [
                    "Choose SPC for any room where water is a risk: kitchens, utility areas, ground floors in monsoon areas, rental flats and shops. It is also the better pick for homes that stay closed for long periods, such as houses owned by families working abroad, because humidity does not make it swell.",
                ],
            },
            {
                "h": "When to choose laminate",
                "paras": [
                    "Choose laminate for bedrooms, living rooms, upstairs floors and air-conditioned offices. It feels warmer and quieter underfoot and looks closer to real timber. Quick-Step HydroSeal treats the plank edges so everyday spills stay on the surface.",
                ],
            },
        ],
        "value": None,
        "faqs": [
            ("Is SPC the same as vinyl flooring?",
             "SPC is a type of rigid vinyl flooring. The difference is its stiff stone-plastic core, which makes it more stable than flexible vinyl sheets or planks."),
            ("Which lasts longer, SPC or laminate?",
             "Both genuine branded products last 10 years or more when laid in the right rooms. SPC lasts longer where there is water or damp. Laminate wears very well in dry rooms."),
            ("Can SPC and laminate be used in the same house?",
             "Yes. A common Kerala plan is SPC in the kitchen and on the ground floor, and laminate in upstairs bedrooms. Matching tones keep the look consistent."),
        ],
        "related": [("/spc-flooring-price-kerala", "SPC flooring price guide"), ("/laminate-flooring-price-kerala", "Laminate flooring price guide"), ("/best-flooring-for-kerala-homes", "Best flooring for Kerala homes")],
        "keywords": ["SPC vs laminate flooring", "SPC or laminate which is better", "SPC vs vinyl flooring", "difference between SPC and laminate"],
    },
    {
        "slug": "best-flooring-for-kerala-homes",
        "kind": "guide",
        "cat": "spc",
        "title": "Best Flooring for Kerala Homes | Trinity Buildmart",
        "desc": "The best flooring for Kerala's humid climate, room by room: SPC, laminate, tiles and wood compared. Advice from the official VOX reseller in Kerala.",
        "h1": "Best Flooring for Kerala Homes, Room by Room",
        "kicker": "Buying guide &bull; Flooring",
        "answer": [
            "The best flooring for Kerala homes is one that handles humidity and monsoon damp without swelling. SPC flooring is the best all-round choice for ground floors, kitchens and renovations over old tiles. Laminate suits dry bedrooms and living rooms. Vitrified tiles remain good for bathrooms and very wet areas. Solid wood needs humidity control to stay stable.",
        ],
        "sections": [
            {
                "h": "Room-by-room recommendations",
                "table": {
                    "caption": "Best flooring for each room in a Kerala home",
                    "head": ["Room", "Best choice", "Why"],
                    "rows": [
                        ["Ground-floor living room", "SPC flooring", "Waterproof core handles slab damp and mopping"],
                        ["Kitchen and utility", "SPC flooring", "Spills and wet feet do not make it swell"],
                        ["Upstairs bedrooms", "Laminate flooring", "Warmer, quieter, wood-like feel in a dry room"],
                        ["Bathroom floor", "Vitrified or anti-skid tiles", "Constant water: tiles are the safe choice"],
                        ["Sit-out, terrace, pool deck", "WPC or natural wood decking", "Built for rain and sun outdoors"],
                        ["Shop or office", "SPC or high-AC laminate", "Takes heavy foot traffic and chairs"],
                    ],
                },
            },
            {
                "h": "Why humidity decides the choice in Kerala",
                "paras": [
                    "Kerala's coastal and midland homes live with high humidity for much of the year, and ground floors also take moisture rising through the slab. Floors with a wood-fibre core can swell at the joints, and cheap unbranded vinyl can lift or curl. Rigid SPC does not swell with water, which is why it has become the go-to choice for Kerala renovations.",
                ],
            },
            {
                "h": "Renovating over old tiles or red oxide",
                "paras": [
                    "SPC and laminate are laid as floating floors, so in most renovations they go straight over an existing level floor without breaking it out. That saves days of work and debris. The old floor must be level and firm, and any loose tiles fixed first.",
                ],
            },
        ],
        "value": None,
        "faqs": [
            ("What is the best flooring for Kerala's climate?",
             "SPC flooring is the most practical all-round choice because its core does not swell with humidity or water. Use laminate in dry rooms and tiles in bathrooms."),
            ("Is wooden flooring good in Kerala?",
             "Solid wood can move with Kerala's humidity unless the room is air-conditioned. Laminate and SPC give a wood look without that risk."),
            ("Can new flooring go over red oxide floors?",
             "Yes, if the red oxide floor is level and sound. SPC or laminate can be laid over it as a floating floor."),
        ],
        "related": [("/spc-vs-laminate-flooring", "SPC vs laminate flooring"), ("/spc-flooring-price-kerala", "SPC flooring price guide"), ("/wpc-decking-price-kerala", "WPC decking price guide")],
        "keywords": ["best flooring for Kerala homes", "best flooring for humid climate", "flooring options Kerala", "best flooring over old tiles"],
    },
    {
        "slug": "toughened-vs-laminated-glass-railing",
        "kind": "guide",
        "cat": "glass",
        "title": "Toughened vs Laminated Glass Railing | Trinity Buildmart",
        "desc": "Toughened vs laminated glass for balcony and staircase railings: safety, cost and where each fits. Saint-Gobain glass advice for Kerala homes.",
        "h1": "Toughened vs Laminated Glass for Railings",
        "kicker": "Buying guide &bull; Glass railings",
        "answer": [
            "For balcony railings, laminated toughened glass is the safer choice: if a panel breaks, the interlayer holds the pieces together and the barrier stays in place. Plain toughened glass is stronger than ordinary glass and breaks into small blunt pieces, but the panel no longer acts as a barrier once broken. It is used where a fall is less of a risk, such as low internal partitions.",
        ],
        "sections": [
            {
                "h": "Toughened vs laminated at a glance",
                "table": {
                    "caption": "Toughened vs laminated toughened glass",
                    "head": ["", "Toughened glass", "Laminated toughened glass"],
                    "rows": [
                        ["How it is made", "Heat-treated single sheet", "Two toughened sheets bonded with an interlayer"],
                        ["If it breaks", "Shatters into small blunt pieces; the panel falls", "Pieces stay bonded; the barrier stays up"],
                        ["Best use", "Shower cubicles, partitions, low internal guards", "Balconies, staircases, high drops"],
                        ["Cost", "Lower", "Higher"],
                        ["Cut after making?", "No", "No"],
                    ],
                },
            },
            {
                "h": "Fittings matter as much as glass",
                "paras": [
                    "Near the coast, choose SS 316 fittings, which resist salt-air corrosion better than SS 304. A top handrail adds stiffness and gives people something to hold on stairs. All sizes and holes must be finalised at measurement, because neither toughened nor laminated toughened glass can be cut afterwards.",
                ],
            },
        ],
        "value": None,
        "faqs": [
            ("Is toughened glass safe for a balcony?",
             "Laminated toughened glass is the recommended choice for balconies because it stays in place if it breaks. Plain toughened glass suits lower-risk uses."),
            ("Why is toughened glass stronger?",
             "Toughening heat-treats the glass, which makes it several times stronger than ordinary glass of the same thickness and makes it break into small blunt pieces instead of sharp shards."),
            ("Do you supply Saint-Gobain glass for railings?",
             f"Yes. Trinity Buildmart supplies Saint-Gobain toughened and laminated glass railings with SS 316 fittings. WhatsApp {PHONE} to arrange measurement."),
        ],
        "related": [("/glass-railing-price-kerala", "Glass railing price guide"), ("/glass-solutions", "Saint-Gobain glass solutions"), ("/shower-cubicle-price-kerala", "Shower cubicle price guide")],
        "keywords": ["toughened vs laminated glass", "laminated glass railing", "balcony glass railing safety", "toughened glass railing Kerala"],
    },
]

# Which guides each category page links to.
CATEGORY_GUIDES = {
    "vox-kerala.html": ["spc-flooring-price-kerala", "fluted-wall-panel-price-kerala", "spc-vs-laminate-flooring", "best-flooring-for-kerala-homes"],
    "quick-step-laminate.html": ["laminate-flooring-price-kerala", "spc-vs-laminate-flooring", "best-flooring-for-kerala-homes"],
    "decking.html": ["wpc-decking-price-kerala", "best-flooring-for-kerala-homes"],
    "glass-solutions.html": ["glass-railing-price-kerala", "shower-cubicle-price-kerala", "toughened-vs-laminated-glass-railing"],
}

# Search terms each category page should also answer to (shown as a plain sentence).
CATEGORY_SYNONYMS = {
    "vox-kerala.html": "Looking for SPC flooring, vinyl flooring, PVC flooring, waterproof flooring, fluted wall panels, PVC ceiling panels or exterior cladding in Kerala? These are all part of the VOX range we supply.",
    "quick-step-laminate.html": "Looking for laminate flooring, wooden flooring, herringbone flooring or scratch-resistant flooring in Kerala? Quick-Step laminate covers all of these.",
    "decking.html": "Looking for WPC decking, wooden decking, pool deck flooring, terrace decking or outdoor flooring in Kerala? We supply both WPC and natural wood decking.",
    "glass-solutions.html": "Looking for glass railings, balcony glass railings, staircase glass railings, shower cubicles, shower partitions or office glass partitions in Kerala? We supply all of these in Saint-Gobain glass.",
}
