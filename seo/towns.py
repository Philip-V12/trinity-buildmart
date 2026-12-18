"""Town data for the location landing pages.

Distances are approximate road distances from the Palarivattom office, rounded.
Edit the text here, then re-run build_location_pages.py.
"""

TOWNS = [
    {
        "slug": "kochi",
        "name": "Kochi",
        "alt": ["Cochin"],
        "district": "Ernakulam",
        "km": None,
        "lead": "Our office is in Palarivattom, in the heart of Kochi, so you can see samples in person, collect material, or have it delivered to your site anywhere in the city.",
        "context": [
            "Kochi is a coastal city, and salt air is hard on outdoor metal and timber. For balcony and staircase railings near the coast we recommend Saint-Gobain laminated toughened glass with SS 316 fittings, which resist salt-air corrosion better than SS 304.",
            "Much of Kochi lives in apartments and villas where the same floor has to handle a wet kitchen and a quiet bedroom. A common plan is VOX SPC flooring in kitchens, utility areas and ground floors, where the core will not swell with water, and Quick-Step laminate in bedrooms and living rooms for a warmer, wood-like feel.",
        ],
        "order": ["spc", "laminate", "glass", "walls", "ceiling", "decking"],
        "faqs": [
            ("Can I see VOX and Quick-Step samples in Kochi?",
             "Yes. Visit our Palarivattom office at 43/1563 A4, Kochapilly Road, Monday to Saturday, 9:30 AM to 6:30 PM, to see VOX, Quick-Step, decking and glass samples. Call or WhatsApp +91 7034911555 before you come so we can keep the right samples ready."),
            ("Which railing glass is best for a Kochi apartment balcony?",
             "Laminated toughened safety glass is the usual choice for balcony railings, because the interlayer holds the pieces together if the glass breaks. Near the coast, pair it with SS 316 fittings, which resist salt-air corrosion better than SS 304."),
        ],
        "near": ["ernakulam", "piravom", "vaikom"],
    },
    {
        "slug": "ernakulam",
        "name": "Ernakulam",
        "alt": [],
        "district": "Ernakulam",
        "km": None,
        "lead": "Trinity Buildmart is based in Palarivattom, Ernakulam, and supplies homes, offices and builders across the district, from Kakkanad, Edappally and Aluva to Tripunithura and Kolenchery.",
        "context": [
            "Many of our Ernakulam customers are architects, interior designers, builders and contractors. Our B2B desk works from your drawings or BOQ and returns itemised pricing with GST billing, physical sample kits and manufacturer technical datasheets, so material approvals move quickly.",
            "For commercial interiors in Ernakulam, a frequent combination is Saint-Gobain toughened glass partitions for cabins and meeting rooms, VOX Linerio slat panels for feature walls, and commercial-grade flooring underneath. For homes, the same branded range covers everything from SPC flooring to WPC decking on the terrace.",
        ],
        "order": ["spc", "walls", "glass", "laminate", "ceiling", "decking"],
        "faqs": [
            ("Do you give BOQ pricing to builders and architects in Ernakulam?",
             "Yes. Send your BOQ or drawings to sales@trinitybuildmart.com or on WhatsApp to +91 7034911555. Our B2B desk returns itemised pricing with GST billing, and can send physical sample kits and technical datasheets for approvals."),
            ("Where is your Ernakulam office?",
             "Trinity Buildmart is at 43/1563 A4, Kochapilly Road, Palarivattom 682025, Ernakulam. The office is open Monday to Saturday, 9:30 AM to 6:30 PM."),
        ],
        "near": ["kochi", "piravom", "vaikom"],
    },
    {
        "slug": "piravom",
        "name": "Piravom",
        "alt": [],
        "district": "Ernakulam",
        "km": 35,
        "lead": "Trinity Buildmart supplies branded flooring, wall panels, decking and glass to Piravom, about 35 km from our Palarivattom office via Tripunithura and Mulanthuruthy.",
        "context": [
            "Piravom sits on the Muvattupuzha river, and most homes here are independent houses with open sit-outs and ground floors that see a lot of monsoon humidity. VOX SPC flooring suits these ground floors well: its stone-plastic core does not swell when it gets wet, unlike wood-fibre boards.",
            "For sit-outs and verandahs facing the rain, WPC decking needs no annual polishing and does not attract termites. If you prefer real timber underfoot, we also supply kiln-dried natural wood decking, which can last 15 to 25 years with regular oiling.",
        ],
        "order": ["spc", "decking", "laminate", "walls", "ceiling", "glass"],
        "faqs": [
            ("Is SPC flooring suitable for ground floors in Piravom?",
             "Yes. SPC flooring has a rigid stone-plastic core that does not swell with water, which makes it a practical choice for ground floors, kitchens and other areas that stay humid during the monsoon."),
        ],
        "near": ["ernakulam", "vaikom", "ettumanoor"],
    },
    {
        "slug": "vaikom",
        "name": "Vaikom",
        "alt": [],
        "district": "Kottayam",
        "km": 40,
        "lead": "Trinity Buildmart supplies VOX, Quick-Step, decking and Saint-Gobain glass to Vaikom, about 40 km south of our Palarivattom office.",
        "context": [
            "Vaikom lies on the eastern shore of Vembanad Lake, and many homes, homestays and lake-facing properties here live with damp air for much of the year. That makes moisture behaviour the first thing to check: VOX SPC flooring and WPC decking both hold up to humidity far better than untreated wood products.",
            "For lake-view decks and homestay sit-outs, co-extruded WPC decking with an anti-slip profile is splinter-free and needs only cleaning. For rooflines and verandah ceilings, VOX Infratop soffit panels give a finished exterior ceiling that does not need repainting.",
        ],
        "order": ["decking", "spc", "ceiling", "walls", "laminate", "glass"],
        "faqs": [
            ("What decking works for a lake-facing home in Vaikom?",
             "Co-extruded WPC decking with an anti-slip profile is the low-maintenance choice for damp, lake-facing decks. It does not splinter or attract termites. The frame underneath needs drainage gaps so water can run off."),
        ],
        "near": ["ettumanoor", "kottayam", "piravom"],
    },
    {
        "slug": "ettumanoor",
        "name": "Ettumanoor",
        "alt": ["Ettumanur"],
        "district": "Kottayam",
        "km": 55,
        "lead": "Trinity Buildmart supplies branded flooring, wall panels, decking and glass to Ettumanoor (Ettumanur), on the MC Road just north of Kottayam, about 55 km from our Palarivattom office.",
        "context": [
            "Ettumanoor has a steady stream of new houses and shop buildings along the MC Road. For new homes, a practical split is VOX SPC flooring for ground floors and kitchens and Quick-Step laminate for upstairs bedrooms, with VOX Linerio slat panels for a living-room feature wall.",
            "For shops and clinics, toughened glass partitions and frameless doors make a small space feel larger and are easy to clean. Toughened glass cannot be cut or drilled after toughening, so every size and hole is fixed at measurement before the glass is ordered.",
        ],
        "order": ["spc", "laminate", "walls", "glass", "ceiling", "decking"],
        "faqs": [
            ("Do you supply glass partitions for shops in Ettumanoor?",
             "Yes. We supply Saint-Gobain toughened glass partitions, frameless doors and shower cubicles. All sizes and holes must be finalised at measurement because toughened glass cannot be cut after toughening. WhatsApp +91 7034911555 to arrange measurement."),
        ],
        "near": ["kottayam", "vaikom", "changanacherry"],
    },
    {
        "slug": "kottayam",
        "name": "Kottayam",
        "alt": [],
        "district": "Kottayam",
        "km": 65,
        "lead": "Trinity Buildmart supplies VOX SPC flooring, wall panels, Quick-Step laminate, WPC and wood decking, and Saint-Gobain glass to Kottayam town and across Kottayam district.",
        "context": [
            "Kottayam district includes the Kumarakom backwater belt, where resorts and homestays need outdoor surfaces that survive constant humidity and heavy guest traffic. Co-extruded WPC decking is the usual pick for pool decks and lakeside walkways, and natural wood decking for terraces where real grain matters.",
            "In Kottayam town, homeowners often combine VOX SPC flooring on the ground floor with Quick-Step laminate upstairs, and VOX Kerradeco or Linerio panels for feature walls. Offices and clinics use Saint-Gobain glass partitions for cabins and consultation rooms.",
        ],
        "order": ["decking", "spc", "laminate", "walls", "glass", "ceiling"],
        "faqs": [
            ("Do you supply resort decking in Kumarakom and Kottayam?",
             "Yes. We supply both co-extruded WPC decking and kiln-dried natural wood decking for resort pool decks, lakeside walkways and terraces in Kottayam district. Send your area and site photos on WhatsApp to +91 7034911555 for a quote."),
        ],
        "near": ["ettumanoor", "changanacherry", "karukachal"],
    },
    {
        "slug": "changanacherry",
        "name": "Changanacherry",
        "alt": ["Changanassery"],
        "district": "Kottayam",
        "km": 80,
        "lead": "Trinity Buildmart supplies branded flooring, wall panels, decking and glass to Changanacherry (Changanassery), on the MC Road between Kottayam and Thiruvalla.",
        "context": [
            "Changanacherry is the gateway to Kuttanad along the AC Road, and homes on the low-lying side often face standing water during the monsoon. Flooring that swells is a costly mistake here. VOX SPC flooring has a waterproof stone-plastic core, so a short spell of water does not ruin it the way it ruins wood-fibre laminate or cheap unbranded vinyl.",
            "On higher ground in town, Quick-Step laminate with HydroSeal is a good fit for bedrooms and living rooms: HydroSeal treats the plank edges so spills stay on the surface. For outdoor sit-outs, WPC decking and VOX Infratop soffit ceilings need no repainting.",
        ],
        "order": ["spc", "laminate", "decking", "ceiling", "walls", "glass"],
        "faqs": [
            ("Which flooring is best for flood-prone homes near Changanacherry?",
             "For areas that may see standing water, SPC flooring is the safer choice because its stone-plastic core does not swell. Laminate has a wood-fibre core and is better kept to rooms that stay dry, such as upstairs bedrooms."),
        ],
        "near": ["thengana", "karukachal", "thiruvalla"],
    },
    {
        "slug": "thengana",
        "name": "Thengana",
        "alt": [],
        "district": "Kottayam",
        "km": 82,
        "lead": "Trinity Buildmart supplies VOX, Quick-Step, decking and Saint-Gobain glass to Thengana, just east of Changanacherry town in Kottayam district.",
        "context": [
            "Thengana is mainly residential, and most enquiries from here are for new houses and renovations: flooring for a full house, a feature wall for the living room, or a sit-out that will not need polishing every year. You do not need to travel to Kochi to compare options. Send your plan or room sizes on WhatsApp and we will return a quote for branded options side by side.",
            "For a typical house, VOX SPC flooring covers the kitchen, utility area and ground floor, Quick-Step laminate covers bedrooms, and VOX Linerio slat panels finish a feature wall. Outdoors, WPC decking handles the monsoon without termites or splinters.",
        ],
        "order": ["spc", "laminate", "walls", "decking", "ceiling", "glass"],
        "faqs": [
            ("Can I get a quote for Thengana without visiting the showroom?",
             "Yes. Send your room sizes, plan or site photos on WhatsApp to +91 7034911555. We will send a quote with GST billing and can arrange sample pieces so you can see the colours before you decide."),
        ],
        "near": ["changanacherry", "karukachal", "kottayam"],
    },
    {
        "slug": "karukachal",
        "name": "Karukachal",
        "alt": [],
        "district": "Kottayam",
        "km": 85,
        "lead": "Trinity Buildmart supplies branded flooring, wall panels, decking and glass to Karukachal, in the hills east of Changanacherry in Kottayam district.",
        "context": [
            "Karukachal is midland hill country, and houses here often have wide sit-outs and verandahs that take driving rain from the side. WPC decking is the low-maintenance choice for those areas, and VOX Infratop soffit panels give verandah ceilings and roof overhangs a clean finish that does not need repainting after every monsoon.",
            "Inside, VOX SPC flooring is a practical replacement for tiles in renovations, because it clicks together over a level base. Quick-Step laminate brings a warmer wood look to bedrooms and upstairs rooms.",
        ],
        "order": ["decking", "ceiling", "spc", "laminate", "walls", "glass"],
        "faqs": [
            ("What is VOX Infratop used for?",
             "VOX Infratop is a soffit system for roof overhangs, verandah ceilings and other exterior ceilings. It gives a finished look without repainting, which suits houses that take heavy monsoon rain."),
        ],
        "near": ["changanacherry", "thengana", "kottayam"],
    },
    {
        "slug": "thiruvalla",
        "name": "Thiruvalla",
        "alt": ["Tiruvalla"],
        "district": "Pathanamthitta",
        "km": 90,
        "lead": "Trinity Buildmart supplies VOX, Quick-Step, decking and Saint-Gobain glass to Thiruvalla (Tiruvalla), on the MC Road in Pathanamthitta district.",
        "context": [
            "Many Thiruvalla homeowners build or renovate while living abroad, so we handle the whole process remotely when needed: plans and photos over WhatsApp, a written quote with GST billing, and samples sent to a family member on site.",
            "For larger homes, a common specification is Saint-Gobain laminated glass for balcony and staircase railings with SS 316 fittings, Quick-Step laminate in bedrooms, VOX SPC flooring for kitchens and ground floors, and WPC decking for terraces and pool surrounds.",
        ],
        "order": ["glass", "laminate", "spc", "decking", "walls", "ceiling"],
        "faqs": [
            ("Can I order for my Thiruvalla home while I am abroad?",
             "Yes. Send plans, room sizes and site photos on WhatsApp to +91 7034911555. We send a written quote with GST billing and can arrange samples for a family member in Thiruvalla."),
        ],
        "near": ["kumbanad", "changanacherry", "karukachal"],
    },
    {
        "slug": "kumbanad",
        "name": "Kumbanad",
        "alt": [],
        "district": "Pathanamthitta",
        "km": 95,
        "lead": "Trinity Buildmart supplies branded flooring, wall panels, decking and glass to Kumbanad, on the TK Road between Thiruvalla and Kozhencherry.",
        "context": [
            "Kumbanad is known for its many large family homes owned by Malayalis working overseas. When the owner is abroad, the materials have to last without anyone around to maintain them, which is why branded products matter here: cheap unbranded imports often start warping or delaminating within two or three years.",
            "For these homes we usually quote VOX SPC flooring for ground floors that may stay closed for months, Quick-Step laminate for bedrooms, Saint-Gobain glass railings with SS 316 fittings for balconies, and WPC decking for terraces. Plans, quotes and samples can all be handled over WhatsApp.",
        ],
        "order": ["spc", "glass", "laminate", "decking", "walls", "ceiling"],
        "faqs": [
            ("Which flooring suits a Kumbanad house that stays closed for long periods?",
             "SPC flooring is a good choice for homes that stay closed for months, because its core does not swell with humidity and it needs no polishing. Keep laminate to rooms that stay dry, such as upstairs bedrooms."),
        ],
        "near": ["thiruvalla", "changanacherry", "karukachal"],
    },
]

# Product blocks. {t} is replaced with the town name.
PRODUCTS = {
    "spc": {
        "h": "SPC Flooring in {t}",
        "kicker": "VOX SPC",
        "p": "Genuine VOX SPC (stone plastic composite) click flooring with a rigid, waterproof core that does not swell. Ideal for ground floors, kitchens and humid rooms.",
        "href": "/vox-kerala",
        "a": "VOX SPC flooring",
    },
    "laminate": {
        "h": "Laminate Flooring in {t}",
        "kicker": "Quick-Step",
        "p": "Belgian Quick-Step laminate with HydroSeal edges, 10x Scratch Guard and the glue-free Uniclic joint. Warm, wood-like floors for bedrooms and living rooms.",
        "href": "/quick-step-laminate",
        "a": "Quick-Step laminate flooring",
    },
    "walls": {
        "h": "Wall Panels in {t}",
        "kicker": "VOX Linerio &amp; Kerradeco",
        "p": "VOX Linerio slat (fluted) panels in S, M and L profiles for feature walls, and Kerradeco decorative wall panels for living rooms, offices and shops.",
        "href": "/vox-kerala",
        "a": "VOX wall panels",
    },
    "ceiling": {
        "h": "Ceiling &amp; Soffit Panels in {t}",
        "kicker": "VOX Infratop &amp; Kerrafront",
        "p": "VOX Infratop soffit panels for verandah ceilings and roof overhangs, and Kerrafront cladding for exterior walls. No repainting after the monsoon.",
        "href": "/vox-kerala",
        "a": "VOX ceiling and cladding panels",
    },
    "decking": {
        "h": "WPC &amp; Wood Decking in {t}",
        "kicker": "Outdoor decking",
        "p": "Co-extruded WPC decking that is termite-proof and splinter-free, and kiln-dried natural wood decking, for sit-outs, terraces, pool decks and resorts.",
        "href": "/decking",
        "a": "WPC and wood decking",
    },
    "glass": {
        "h": "Glass Partitions &amp; Railings in {t}",
        "kicker": "Saint-Gobain glass",
        "p": "Saint-Gobain toughened glass partitions, 10 mm and 12 mm frameless shower cubicles, and laminated glass railings with SS 316 fittings.",
        "href": "/glass-solutions",
        "a": "Saint-Gobain glass partitions and railings",
    },
}
