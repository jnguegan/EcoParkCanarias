# EcoPark Canarias — English content (main language)
# h1/h2 may contain <em>…</em>. Body text supports *em*, **strong** and [link](@page-key).
# Spanish (es.py) and French (fr.py) follow the same structure.

UI = {
    "lang_names": {"en": "English", "es": "Español", "fr": "Français"},
    "language": "Language",
    "skip": "Skip to content",
    "menu": "Menu",
    "close": "Close",
    "main_nav": "Main navigation",
    "brand_sub": "Tsolepou International SLU",
    "register": "Contact us",
    "discover": "Discover",
    "all": "All",
    "concept": "Concept · proposed",
    "impression": "Artist's impression",
    "illustration": "Illustration",
    "slogan": "A subtropical fruit finca in the sun of the Canary Islands.",
    "motto": "Grow. Learn. Share. Preserve.",
    "status_h": "Project status",
    "status_p": "EcoPark Canarias is in its first phase: the land in Granadilla de Abona is being prepared for planting. Get in touch to follow the project or to work with us.",
    "nav": {
        "home": "Home", "finca": "The Finca", "learning": "Learning & Training", "about": "About",
        "contact": "Contact", "legal": "Legal notice", "privacy": "Privacy", "thank-you": "Thank you",
    },
    "footer_about": "A sustainable fruit finca and outdoor learning project in the south of Tenerife, Canary Islands.",
    "footer_explore": "Explore",
    "footer_project": "The project",
    "footer_statement": "EcoPark Canarias is a project of Tsolepou International SLU, a company based in the Canary Islands, Spain.",
    "footer_found_site": "Company website",
    "footer_proj_site": "Project website",
    "newsletter": {
        "h": "Follow the finca",
        "p": "Occasional news from the land: planting, first harvests and new programmes.",
        "ph": "Your email address",
        "btn": "Subscribe",
        "note": "You can unsubscribe at any time. See our [privacy notice](@privacy).",
    },
    "js": {
        "close": "Close",
        "concept": "Concept · proposed",
    },
    "f": {
        "name": "Full name", "email": "Email", "org": "Organisation", "subject": "Subject", "message": "Message",
        "optional": "optional", "choose": "Please choose",
        "consent": "I agree that Tsolepou International SLU may use these details to reply to me, as described in the {privacy}.",
        "privacy_link": "privacy notice",
        "submit_contact": "Send message",
        "note": "We reply to every message, usually within a few working days.",
    },
    "thanks": {
        "h": "Thank you",
        "p": "Your message has reached the EcoPark Canarias team. We will be in touch with you.",
        "ctas": [("Back to the homepage", "@home"), ("Discover the finca", "@finca")],
    },
    "notfound": {
        "h": "Lost among the trees",
        "p": "The page you are looking for does not exist or has moved.",
        "ctas": [("Back to the homepage", "@home"), ("Contact us", "@contact")],
    },
}

PAGES = {}

# ------------------------------------------------------------------ HOME
PAGES["home"] = {
    "title": "EcoPark Canarias | Subtropical fruit finca in the south of Tenerife",
    "desc": "EcoPark Canarias: a sustainable subtropical fruit finca in Granadilla de Abona, in the south of Tenerife. Avocados, mangoes, citrus, passion fruit, papaya and peaches, bees and hands-on farm learning. A project of Tsolepou International SLU.",
    "sections": [
        {"t": "hero", "img": "hero-home", "alt": "The finca's surroundings in Granadilla de Abona: native tabaiba, terraced fields, volcanic hills and the Atlantic Ocean",
         "eyebrow": "Tsolepou International · Tenerife",
         "h1": "EcoPark Canarias", "slogan": "Grown in the Canary sun.",
         "tag": "A subtropical fruit finca on the volcanic land of south Tenerife.",
         "ctas": [("Discover the finca", "@finca"), ("Learning & Training", "@learning")],
         "meta": "<b>Tenerife</b>Canary Islands · Spain"},
        {"t": "split", "img": "home-intro", "alt": "Green fields of the finca with the Atlantic Ocean in the distance", "ico": "sun",
         "eyebrow": "Our first site", "h2": "Bringing rustic land <em>back to life</em>",
         "body": ["In Granadilla de Abona, in the sunny south of Tenerife, a piece of rustic farmland is being brought back into production.",
                  "EcoPark Canarias is turning it into a subtropical fruit finca: avocados first, alongside mangoes, lemons, limes, passion fruit, papaya and peaches, with a few beehives to help the orchard thrive.",
                  "The finca will grow fruit with care for the soil, the water and the neighbourhood, and open its gates to people who want to learn how it is done."],
         "ctas": [("Discover the finca", "@finca", "dark"), ("About the project", "@about", "line")]},
        {"t": "cards", "tone": "alt", "eyebrow": "What we grow", "h2": "Avocados and the fruit of the <em>subtropics</em>",
         "lead": "The volcanic soil and year-round sunshine of south Tenerife suit subtropical fruit. These are the trees at the heart of the orchard.",
         "items": [
             {"ico": "avocado", "h": "Avocado", "p": "Our main crop. Tenerife's climate is ideal for avocados, and they will fill most of the orchard.", "hl": True},
             {"ico": "fruit", "h": "Mango", "p": "Sweet, sun-loving mangoes, well suited to the warm south of the island."},
             {"ico": "sun", "h": "Lemon and lime", "p": "Citrus trees that give fruit through much of the year."},
             {"ico": "fruit", "h": "Passion fruit", "p": "Maracuyá: fast-growing vines that climb and fruit generously."},
             {"ico": "fruit", "h": "Papaya", "p": "Quick to grow and quick to fruit, a classic of the Canary Islands."},
             {"ico": "fruit", "h": "Peach", "p": "Melocotón: a summer favourite to complete the orchard."},
         ], "pillars": True},
        {"t": "tiles", "eyebrow": "Explore EcoPark Canarias", "h2": "One finca, <em>many ways</em> to grow",
         "items": [
             {"img": "tile-finca", "h": "The finca", "p": "Rustic land in Granadilla de Abona, being prepared for the orchard.", "href": "@finca"},
             {"img": "tile-bees", "h": "Bees and pollination", "p": "A few beehives to pollinate the trees and produce local honey.", "href": "@finca#bees"},
             {"img": "tile-learning", "h": "Learning and training", "p": "An outdoor classroom for hands-on farming skills.", "href": "@learning"},
             {"img": "tile-islands", "h": "Room to grow", "p": "Tenerife is the first site. Other islands could follow.", "href": "@about#islands"},
         ]},
        {"t": "statement", "tone": "alt", "text": "Bringing rustic land back to life, one tree at a time.",
         "sub": "Grow. Learn. Share. Preserve."},
        {"t": "fband", "h": "A project of Tsolepou International SLU",
         "p": "A Canary Islands company working in project management and business connections between Europe and Africa."},
        {"t": "band", "img": "band", "eyebrow": "First phase",
         "h2": "Follow the finca <em>from the first tree</em>",
         "p": "Work on the land is getting under way. Get in touch to follow the project, to partner with us or to bring a group to learn.",
         "ctas": [("Contact us", "@contact"), ("Learning & Training", "@learning")]},
    ],
}

# ------------------------------------------------------------------ THE FINCA
PAGES["finca"] = {
    "title": "The Finca | Avocados and subtropical fruit in Granadilla de Abona | EcoPark Canarias",
    "desc": "The EcoPark Canarias finca in Granadilla de Abona, south Tenerife: avocados, mangoes, lemons, limes, passion fruit, papaya and peaches, beehives and careful, sustainable farming.",
    "sections": [
        {"t": "phero", "img": "hero-finca", "alt": "Fields of the finca in Granadilla de Abona below a volcanic hill",
         "h1": "The <em>Finca</em>",
         "lead": "Subtropical fruit on volcanic land, in the sunny south of Tenerife."},
        {"t": "split", "img": "finca-intro", "alt": "Rustic farmland in Granadilla de Abona", "ico": "mountain",
         "eyebrow": "Granadilla de Abona", "h2": "Volcanic soil, <em>year-round sun</em>",
         "body": ["The finca lies in Granadilla de Abona, in the south of Tenerife, on rustic land with a long history of farming.",
                  "Between the slopes of Mount Teide and the Atlantic, the south of the island enjoys sunshine almost every day of the year. With careful watering and good soil, it is a natural home for subtropical fruit.",
                  "After some years without cultivation, the land is now being cleared and prepared, ready for planting."]},
        {"t": "cards", "tone": "alt", "id": "fruit", "eyebrow": "The orchard", "h2": "Our <em>fruit trees</em>",
         "lead": "Avocado leads the orchard, with a mix of subtropical and Mediterranean fruit around it. More varieties can join as the finca grows.",
         "items": [
             {"ico": "avocado", "h": "Avocado", "p": "The heart of the finca. Avocados thrive in Tenerife's mild climate and will be the main crop, planted in several varieties to spread the harvest across the year.", "hl": True},
             {"ico": "fruit", "h": "Mango", "p": "Mangoes love warmth and light. The south of Tenerife gives them both, for fragrant fruit in late summer and autumn."},
             {"ico": "sun", "h": "Lemon and lime", "p": "Hardy, productive citrus trees that bring fruit through much of the year and fresh scent to the orchard."},
             {"ico": "fruit", "h": "Passion fruit", "p": "Maracuyá vines grow quickly on trellises and give aromatic fruit within their first years."},
             {"ico": "fruit", "h": "Papaya", "p": "Papaya grows fast and fruits early, making it one of the first harvests on the finca."},
             {"ico": "fruit", "h": "Peach", "p": "Melocotón trees add a summer harvest and a touch of the Mediterranean to the orchard."},
         ], "pillars": True},
        {"t": "split", "id": "bees", "img": "finca-bees", "alt": "Native tabaiba shrubs beside a stone wall on the finca", "ico": "bee", "rev": True,
         "eyebrow": "Bees at the finca", "h2": "A few hives for a <em>healthy orchard</em>",
         "body": ["A small number of beehives will help pollinate the fruit trees and support local biodiversity.",
                  "The hives will be placed with care, at a safe distance from paths and neighbours, and looked after with good beekeeping practice. In time, they will give a little local honey from the finca's own flowers."]},
        {"t": "checks", "tone": "alt", "eyebrow": "How we farm", "h2": "Careful with soil, water and <em>neighbours</em>", "cols": 3,
         "items": ["Water used carefully, with efficient irrigation", "Healthy soil built with compost and mulch",
                   "A mix of trees rather than a single crop", "Bees for natural pollination",
                   "Nothing wasted: prunings and fallen fruit go back to the soil", "Respect for neighbours and the local landscape",
                   "Local knowledge and local suppliers", "Farming within the rules for rustic land", "Learning shared with others"]},
        {"t": "timeline", "eyebrow": "How the finca will grow", "h2": "From bare land to a <em>living orchard</em>",
         "lead": "The main stages of the project. We will share progress as each one moves forward.",
         "items": [
             ("Stage 1", "Preparing the land", "Clearing, improving the soil and bringing water back to the fields."),
             ("Stage 2", "Planting the orchard", "Avocados first, then mango, citrus, passion fruit, papaya and peach."),
             ("Stage 3", "Bees and first harvests", "The first hives arrive, and the fast-growing trees give their first fruit."),
             ("Stage 4", "Sharing the finca", "Hands-on learning and training for groups, once the orchard is established."),
         ]},
        {"t": "photos", "tone": "alt", "eyebrow": "Where we start", "h2": "The land <em>today</em>",
         "lead": "Photos taken in December 2026, as the clearing begins. We will share the changes as the orchard takes shape.",
         "items": [
             ("land-1", "Cleared ground between the old stone walls"),
             ("land-2", "Ready for planting, with the village and volcanic hills beyond"),
             ("land-3", "A path through the finca towards the volcanic hill"),
             ("land-4", "The finca's old water reservoir"),
             ("land-5", "Stones gathered during clearing"),
             ("land-6", "Volcanic stones and native tabaiba, with the Atlantic in the distance"),
         ]},
        {"t": "map", "eyebrow": "Where we are", "h2": "In the south of <em>Tenerife</em>",
         "title": "Map of Tenerife, Canary Islands",
         "note": "The map shows the island of Tenerife. The finca is in the municipality of Granadilla de Abona, in the south of the island; its exact location is not published."},
        {"t": "band", "img": "band", "eyebrow": "Get involved", "h2": "Interested in the <em>finca</em>?",
         "p": "Whether you would like to follow the project, partner with us or buy fruit in the future, we would be glad to hear from you.",
         "ctas": [("Contact us", "@contact"), ("Learning & Training", "@learning")]},
    ],
}

# ------------------------------------------------------------------ LEARNING & TRAINING
PAGES["learning"] = {
    "title": "Learning & Training | Hands-on farm learning in Tenerife | EcoPark Canarias",
    "desc": "Learning and training at EcoPark Canarias: hands-on, outdoor learning in subtropical fruit growing, sustainable farming and beekeeping in the south of Tenerife.",
    "sections": [
        {"t": "phero", "img": "hero-learning", "alt": "A path between traditional stone walls on the finca",
         "h1": "Learning & <em>Training</em>",
         "lead": "An outdoor classroom where people learn by doing."},
        {"t": "split", "img": "learning-intro", "alt": "A handful of the finca's volcanic soil", "ico": "seed",
         "eyebrow": "Learning on the land", "h2": "The finca as an <em>outdoor classroom</em>",
         "body": ["EcoPark Canarias is more than an orchard. It is a place to learn practical skills in the open air: how to plant and care for fruit trees, how to look after the soil and use water wisely, and how bees and orchards work together.",
                  "We want to welcome young people, students and groups, working with schools, training centres and youth organisations in the Canary Islands, in Europe and beyond."]},
        {"t": "cards", "tone": "alt", "eyebrow": "What participants can learn", "h2": "Practical skills, <em>real results</em>",
         "items": [
             {"ico": "tree", "h": "Planting and tree care", "p": "Preparing the ground, planting young trees and helping them grow strong."},
             {"ico": "tools", "h": "Pruning and grafting", "p": "Shaping trees for healthy growth and good harvests."},
             {"ico": "seed", "h": "Soil and compost", "p": "Building healthy soil with compost, mulch and organic matter."},
             {"ico": "drop", "h": "Water-wise farming", "p": "Efficient irrigation and saving water in a dry climate."},
             {"ico": "bee", "h": "Beekeeping basics", "p": "How bees live, how they pollinate the orchard and how hives are cared for."},
             {"ico": "avocado", "h": "From harvest to market", "p": "Picking, sorting and selling fruit: the business side of a small farm."},
         ]},
        {"t": "checks", "eyebrow": "Who it is for", "h2": "Open to <em>learners</em> of all kinds", "cols": 3,
         "items": ["Young people and youth organisations", "Schools and vocational training centres", "Universities and students",
                   "International exchange groups", "Community groups and associations", "Anyone curious about sustainable farming"]},
        {"t": "notice", "ico": "pen", "h": "Programmes in preparation",
         "body": ["Our learning and training programmes are being prepared alongside the orchard. Content, formats and dates will be shared when they are ready.",
                  "Organisations interested in working with us are welcome to get in touch now."]},
        {"t": "band", "img": "band", "eyebrow": "For organisations", "h2": "Let's build learning <em>together</em>",
         "p": "Schools, training centres and youth organisations: tell us what you have in mind and we will see how the finca can be part of it.",
         "ctas": [("Contact us", "@contact"), ("Discover the finca", "@finca")]},
    ],
}

# ------------------------------------------------------------------ ABOUT
PAGES["about"] = {
    "title": "About EcoPark Canarias | A project of Tsolepou International SLU",
    "desc": "About EcoPark Canarias, a sustainable agriculture and learning project of Tsolepou International SLU in the Canary Islands. Our vision, mission and values.",
    "sections": [
        {"t": "phero", "img": "hero-about", "alt": "Stone walls and native plants on the finca below a volcanic hill",
         "h1": "About <em>EcoPark Canarias</em>",
         "lead": "Sustainable farming and learning in the Canary Islands."},
        {"t": "split", "img": "about-intro", "alt": "Green fields and volcanic hills in Granadilla de Abona", "ico": "compass",
         "eyebrow": "Who we are", "h2": "A project of <em>Tsolepou International</em>",
         "body": ["EcoPark Canarias is a project of Tsolepou International SLU, a company based in the Canary Islands that works in project management and business connections between Europe and Africa.",
                  "With EcoPark Canarias, the company is bringing rustic land back into use: growing subtropical fruit sustainably, supporting biodiversity and sharing practical farming knowledge with others.",
                  "Learn more about the company at [www.tsolepou.com](https://tsolepou.com)."]},
        {"t": "cards", "tone": "alt", "cols": 2, "eyebrow": "Why we exist", "h2": "Vision and mission",
         "items": [
             {"ico": "sun", "h": "Our vision", "p": "Productive, sustainable fincas across the Canary Islands, where good fruit is grown and good farming is learned."},
             {"ico": "compass", "h": "Our mission", "p": "To bring rustic land back to life with subtropical fruit, care for the soil, water and biodiversity, and open the finca to people who want to learn."},
         ]},
        {"t": "checks", "eyebrow": "What guides us", "h2": "Our values", "cols": 3,
         "items": ["Care for the land", "Responsible use of water", "Biodiversity and bees",
                   "Good neighbours", "Learning by doing", "Quality and honesty"]},
        {"t": "split", "id": "islands", "tone": "alt", "img": "about-islands", "alt": "View over the south coast of Tenerife towards the Atlantic", "ico": "island", "rev": True,
         "eyebrow": "Room to grow", "h2": "One name, <em>several islands</em>",
         "body": ["We chose the name EcoPark Canarias, rather than a single island, on purpose.",
                  "Tenerife is our first site. In the future, the same approach could take root on other islands of the archipelago, such as Gran Canaria, Lanzarote or Fuerteventura."]},
        {"t": "fband", "h": "Tsolepou International SLU",
         "p": "Project management and business connections between Europe and Africa, from the Canary Islands."},
        {"t": "band", "img": "band", "eyebrow": "First phase", "h2": "Follow EcoPark Canarias as it <em>takes root</em>",
         "p": "The project is in its first phase. Get in touch to hear about progress or to work with us.",
         "ctas": [("Contact us", "@contact"), ("Discover the finca", "@finca")]},
    ],
}

# ------------------------------------------------------------------ CONTACT
PAGES["contact"] = {
    "title": "Contact | EcoPark Canarias",
    "desc": "Contact EcoPark Canarias, a project of Tsolepou International SLU in the south of Tenerife.",
    "sections": [
        {"t": "phero", "img": "hero-contact", "alt": "Green fields on the finca with the Atlantic beyond", "small": True,
         "h1": "Contact <em>us</em>", "lead": "Questions about EcoPark Canarias? We would be glad to hear from you."},
        {"t": "form", "kind": "contact", "eyebrow": "Get in touch", "h2": "Send us a <em>message</em>",
         "body": ["Your message goes directly to the EcoPark Canarias team at Tsolepou International SLU."],
         "list": ["Email: [tsolepousl@gmail.com](mailto:tsolepousl@gmail.com)",
                  "Phone and WhatsApp: [+34 624 427 903](tel:+34624427903)",
                  "For schools and organisations, see [Learning & Training](@learning).",
                  "Company website: [www.tsolepou.com](https://tsolepou.com)"]},
    ],
}

# ------------------------------------------------------------------ LEGAL
PAGES["legal"] = {
    "title": "Legal notice | EcoPark Canarias",
    "desc": "Legal notice for www.ecoparkcanarias.com.",
    "sections": [
        {"t": "phero", "img": "hero-legal", "small": True, "h1": "Legal <em>notice</em>"},
        {"t": "legal", "blocks": [
            ("Publisher", ["This website, www.ecoparkcanarias.com, is published by **Tsolepou International SLU**, a company registered in the Canary Islands, Spain. EcoPark Canarias is a project of Tsolepou International SLU.",
                           "Email: [tsolepousl@gmail.com](mailto:tsolepousl@gmail.com) · Phone: +34 624 427 903 · Company website: [www.tsolepou.com](https://tsolepou.com)."]),
            ("Hosting", ["The website is hosted by Netlify, Inc., San Francisco, California, United States (www.netlify.com)."]),
            ("Project status", ["EcoPark Canarias is in its first phase. The orchard, activities and programmes described on this website are planned and may change. Illustrations show the project's character, not existing facilities. No sales, bookings or payments are made through this website."]),
            ("Intellectual property", ["The texts, logos, illustrations and photographs on this website are protected. They may not be reproduced without the prior written permission of Tsolepou International SLU."]),
            ("Liability", ["We take care to keep this website accurate and up to date but cannot guarantee that all information is complete or current. Links to external websites are provided for convenience; we are not responsible for their content."]),
        ]},
    ],
}

# ------------------------------------------------------------------ PRIVACY
PAGES["privacy"] = {
    "title": "Privacy notice | EcoPark Canarias",
    "desc": "How EcoPark Canarias and Tsolepou International SLU handle personal data sent through this website.",
    "sections": [
        {"t": "phero", "img": "hero-privacy", "small": True, "h1": "Privacy <em>notice</em>"},
        {"t": "legal", "blocks": [
            ("Who is responsible", ["Tsolepou International SLU, Canary Islands, Spain, is responsible for personal data collected through www.ecoparkcanarias.com. You can reach us at [tsolepousl@gmail.com](mailto:tsolepousl@gmail.com) or through our [contact form](@contact)."]),
            ("What we collect", ["We only collect the information you choose to send us through our forms:",
                                 ["Contact form: name, email, optional organisation, subject and message;",
                                  "Newsletter: your email address."]]),
            ("Why we use it", ["To reply to your message and, if you subscribed, to send you occasional news about EcoPark Canarias. We rely on your consent and on our legitimate interest in answering the requests you send us. We do not sell your data."]),
            ("Who processes it", ["Forms are processed by our hosting provider, Netlify, Inc., which may store data on servers in the United States. Data is shared only with the Tsolepou International SLU team members who need it to reply to you."]),
            ("How long we keep it", ["We keep messages for as long as needed to handle them and follow up. Newsletter subscriptions are kept until you unsubscribe."]),
            ("Your rights", ["You can ask to access, correct or delete your data, object to its use or withdraw your consent at any time by writing to us. You may also complain to the Spanish Data Protection Agency (Agencia Española de Protección de Datos, www.aepd.es)."]),
            ("Cookies and third parties", ["This website does not use advertising or tracking cookies. Fonts are hosted on our own server. The map on [The Finca](@finca) page is provided by OpenStreetMap, which receives your IP address when the map loads."]),
        ]},
    ],
}

PAGES["thank-you"] = {"title": "Thank you | EcoPark Canarias", "desc": "Thank you for contacting EcoPark Canarias.", "sections": []}
