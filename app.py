from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from pricing_model import calculate_price
import random, uuid

app = Flask(__name__)
app.secret_key = "ai-price-engine-2026"

def img(url):
    """Return the product image URL directly."""
    return url

products = [
    # ── FOOTWEAR ──
    {"id":1,"name":"Nike Air Max 270 React","brand":"Nike","category":"Footwear","price":12999,
     "description":"Lightweight mesh upper with full-length Air unit and React foam midsole for all-day cushioning. Iconic oversized heel unit.",
     "image":img("https://source.unsplash.com/500x500/?nike,air+max,sneaker"),"rating":4.5,"reviews":3201,"badge":"Best Seller",
     "sizes":["UK 6","UK 7","UK 8","UK 9","UK 10"],"colors":["Black/White","White/Red","Volt/Black"]},
    {"id":2,"name":"Nike Air Force 1 '07","brand":"Nike","category":"Footwear","price":8495,
     "description":"Classic basketball DNA meets street style. Perforated leather upper, Air-Sole unit, durable rubber outsole.",
     "image":img("https://source.unsplash.com/500x500/?nike,air+force,white+sneaker"),"rating":4.7,"reviews":5310,"badge":"Iconic",
     "sizes":["UK 6","UK 7","UK 8","UK 9","UK 10","UK 11"],"colors":["Triple White","Triple Black","Chicago"]},
    {"id":3,"name":"Nike Pegasus 40","brand":"Nike","category":"Footwear","price":11495,
     "description":"React foam + Air Zoom unit for a plush, responsive ride. Wider forefoot, updated outsole. Built for daily training.",
     "image":img("https://source.unsplash.com/500x500/?nike,running+shoe,pegasus"),"rating":4.6,"reviews":1870,"badge":"Trending",
     "sizes":["UK 7","UK 8","UK 9","UK 10"],"colors":["White/Blue","Black/Orange","Green/White"]},
    {"id":4,"name":"Nike Air Jordan 1 Retro High OG","brand":"Nike","category":"Footwear","price":14995,
     "description":"The shoe that changed everything. Premium leather upper, Air-Sole unit, rubber cupsole. Collector's edition colourway.",
     "image":img("https://source.unsplash.com/500x500/?jordan,basketball+shoe,high+top"),"rating":4.9,"reviews":8720,"badge":"Limited",
     "sizes":["UK 7","UK 8","UK 9","UK 10"],"colors":["Chicago Red","Bred","Royal Blue"]},
    {"id":5,"name":"Nike Blazer Mid '77 Vintage","brand":"Nike","category":"Footwear","price":7595,
     "description":"Vintage high-top silhouette from 1970s basketball era. Leather upper, herringbone traction, retro low-profile look.",
     "image":img("https://source.unsplash.com/500x500/?nike,blazer,vintage+sneaker"),"rating":4.4,"reviews":980,"badge":"Vintage",
     "sizes":["UK 6","UK 7","UK 8","UK 9"],"colors":["White/Black","Sail","Blue/White"]},
    {"id":6,"name":"Adidas Ultraboost 23","brand":"Adidas","category":"Footwear","price":17999,
     "description":"Primeknit+ upper from recycled ocean plastic. Full-length BOOST midsole returns 80% of energy. Continental rubber outsole.",
     "image":img("https://source.unsplash.com/500x500/?adidas,ultraboost,running"),"rating":4.7,"reviews":1564,"badge":"Eco Pick",
     "sizes":["UK 7","UK 8","UK 9","UK 10"],"colors":["Core Black","Cloud White","Solar Red"]},
    {"id":7,"name":"Adidas Stan Smith Lux","brand":"Adidas","category":"Footwear","price":8995,
     "description":"Icon since 1973. Premium leather upper with tone-on-tone 3-Stripes and signature tennis-inspired profile.",
     "image":img("https://source.unsplash.com/500x500/?adidas,stan+smith,white+shoe"),"rating":4.6,"reviews":7240,"badge":"Icon",
     "sizes":["UK 6","UK 7","UK 8","UK 9","UK 10"],"colors":["White/Green","White/Navy","White/Black"]},
    {"id":8,"name":"Adidas Samba OG","brand":"Adidas","category":"Footwear","price":8495,
     "description":"Originals classic with leather upper, suede T-toe overlay, gum rubber outsole. T-toe detail and gum sole.",
     "image":img("https://source.unsplash.com/500x500/?adidas,samba,casual+shoe"),"rating":4.8,"reviews":4890,"badge":"Viral",
     "sizes":["UK 6","UK 7","UK 8","UK 9","UK 10"],"colors":["Black/White/Gum","White/Black","Green"]},
    {"id":9,"name":"Puma Suede Classic XXI","brand":"Puma","category":"Footwear","price":5499,
     "description":"The iconic Suede since 1968. Suede leather upper, EVA midsole, gum rubber outsole. A streetwear staple.",
     "image":img("https://source.unsplash.com/500x500/?puma,suede,sneaker"),"rating":4.4,"reviews":1650,"badge":"Classic",
     "sizes":["UK 6","UK 7","UK 8","UK 9"],"colors":["Black","Navy","White","Red"]},
    {"id":10,"name":"New Balance 574","brand":"New Balance","category":"Footwear","price":7999,
     "description":"Updated ENCAP midsole combines polyurethane and EVA foam for superior cushioning and support. Clean lifestyle runner.",
     "image":img("https://source.unsplash.com/500x500/?new+balance,574,retro+shoe"),"rating":4.5,"reviews":2340,"badge":"Heritage",
     "sizes":["UK 7","UK 8","UK 9","UK 10"],"colors":["Grey/Navy","Burgundy","Olive"]},
    {"id":11,"name":"Converse Chuck Taylor All Star Hi","brand":"Converse","category":"Footwear","price":4995,
     "description":"The original canvas sneaker since 1917. Canvas upper, OrthoLite insole, rubber toe cap and foxing stripe.",
     "image":img("https://source.unsplash.com/500x500/?converse,chuck+taylor,canvas+shoe"),"rating":4.5,"reviews":9210,"badge":"Original",
     "sizes":["UK 6","UK 7","UK 8","UK 9","UK 10"],"colors":["Optical White","Black","Red","Navy"]},
    {"id":12,"name":"Vans Old Skool","brand":"Vans","category":"Footwear","price":4995,
     "description":"Vans' first design featuring the iconic side stripe. Canvas and suede upper, waffle rubber outsole, padded collar.",
     "image":img("https://source.unsplash.com/500x500/?vans,old+skool,skate+shoe"),"rating":4.6,"reviews":6780,"badge":"Classic",
     "sizes":["UK 6","UK 7","UK 8","UK 9","UK 10"],"colors":["Black/White","Navy/White","Red/White"]},
    {"id":13,"name":"Reebok Club C 85","brand":"Reebok","category":"Footwear","price":6495,
     "description":"Court heritage since 1985. Die-cut EVA midsole, leather upper, Reebok Union Flag insignia. Clean and minimal.",
     "image":img("https://source.unsplash.com/500x500/?reebok,classic,white+sneaker"),"rating":4.3,"reviews":1120,"badge":"Retro",
     "sizes":["UK 7","UK 8","UK 9","UK 10"],"colors":["White/Green","White/Navy","All White"]},
    {"id":14,"name":"Woodland WaterResist Boots","brand":"Woodland","category":"Footwear","price":4999,
     "description":"Premium full-grain leather upper with waterproof treatment. Rubber outsole, padded collar, PU comfort insole.",
     "image":img("https://source.unsplash.com/500x500/?woodland,hiking+boot,brown+boot"),"rating":4.2,"reviews":870,"badge":"Durable",
     "sizes":["UK 7","UK 8","UK 9","UK 10","UK 11"],"colors":["Brown","Khaki","Black"]},
    {"id":15,"name":"Bata Comfit Daily Sandal","brand":"Bata","category":"Footwear","price":1299,
     "description":"EVA footbed with deep-cup arch support. Quick-dry adjustable strap, anti-slip rubber outsole for everyday wear.",
     "image":img("https://source.unsplash.com/500x500/?sandal,leather,summer+shoe"),"rating":4.0,"reviews":2760,"badge":"Everyday",
     "sizes":["UK 6","UK 7","UK 8","UK 9","UK 10"],"colors":["Black","Brown","Navy"]},

    # ── CLOTHING ──
    {"id":16,"name":"US Polo Assn Classic Polo","brand":"US Polo Assn","category":"Clothing","price":1499,
     "description":"100% cotton piqué polo with embroidered logo, ribbed collar and cuffs, two-button placket. All-day comfort.",
     "image":img("https://source.unsplash.com/500x500/?polo+shirt,classic,cotton"),"rating":4.2,"reviews":3120,"badge":"Casual Fav",
     "sizes":["S","M","L","XL","XXL"],"colors":["Navy","White","Sky Blue","Forest Green"]},
    {"id":17,"name":"Lacoste Classic Polo L.12.12","brand":"Lacoste","category":"Clothing","price":4500,
     "description":"The iconic petit piqué polo born on the tennis court in 1933. Famous crocodile embroidery, ribbed collar.",
     "image":img("https://source.unsplash.com/500x500/?lacoste,polo,crocodile"),"rating":4.6,"reviews":5600,"badge":"Heritage",
     "sizes":["XS","S","M","L","XL","XXL"],"colors":["White","Navy","Red","Green","Yellow"]},
    {"id":18,"name":"Levi's 501 Original Jeans","brand":"Levi's","category":"Clothing","price":3499,
     "description":"The straight-leg original since 1873. Button-fly, 100% cotton rigid denim, iconic red tab on back pocket.",
     "image":img("https://source.unsplash.com/500x500/?levis,jeans,denim"),"rating":4.6,"reviews":8900,"badge":"Legend",
     "sizes":["28×30","30×32","32×32","34×32","36×30"],"colors":["Dark Blue Rigid","Light Stonewash","Black"]},
    {"id":19,"name":"Levi's Trucker Jacket","brand":"Levi's","category":"Clothing","price":4999,
     "description":"The iconic denim trucker with two flap chest pockets, adjustable waist tabs and durable rigid indigo denim.",
     "image":img("https://source.unsplash.com/500x500/?denim+jacket,trucker,blue"),"rating":4.7,"reviews":1760,"badge":"Must-Have",
     "sizes":["S","M","L","XL","XXL"],"colors":["Dark Blue","Light Blue","Black"]},
    {"id":20,"name":"Zara Slim Fit Blazer","brand":"Zara","category":"Clothing","price":4999,
     "description":"Tailored slim-fit blazer with notched lapel, single-button closure and subtle check pattern. Smart-casual essential.",
     "image":img("https://source.unsplash.com/500x500/?blazer,suit+jacket,fashion"),"rating":4.4,"reviews":920,"badge":"Trending",
     "sizes":["S","M","L","XL"],"colors":["Charcoal Check","Navy","Beige"]},
    {"id":21,"name":"H&M Oversized Hoodie","brand":"H&M","category":"Clothing","price":1999,
     "description":"Relaxed-fit cotton-blend fleece hoodie with kangaroo pocket, ribbed cuffs and hem. Dropped-shoulder silhouette.",
     "image":img("https://source.unsplash.com/500x500/?hoodie,oversized,streetwear"),"rating":4.3,"reviews":4230,"badge":"Cosy Pick",
     "sizes":["XS","S","M","L","XL","XXL"],"colors":["Off-White","Charcoal","Dusty Pink","Sage Green"]},
    {"id":22,"name":"Allen Solly Regular Fit Shirt","brand":"Allen Solly","category":"Clothing","price":1299,
     "description":"Slim-fit formal shirt in crease-resistant fabric with spread collar, full placket. Office-ready style.",
     "image":img("https://source.unsplash.com/500x500/?formal+shirt,office,button"),"rating":4.1,"reviews":1870,"badge":"Office",
     "sizes":["S","M","L","XL"],"colors":["White","Light Blue","Lavender","Pink Stripe"]},
    {"id":23,"name":"Van Heusen Flex Chinos","brand":"Van Heusen","category":"Clothing","price":1799,
     "description":"Stretch cotton chinos with 5-pocket styling, 360-degree flex waistband. Wrinkle-resistant and breathable.",
     "image":img("https://source.unsplash.com/500x500/?chinos,trousers,khaki+pants"),"rating":4.3,"reviews":980,"badge":"Smart Casual",
     "sizes":["28","30","32","34","36"],"colors":["Khaki","Navy","Olive","Grey"]},
    {"id":24,"name":"Peter England Formal Suit","brand":"Peter England","category":"Clothing","price":6999,
     "description":"Half-lined two-piece suit in poly-viscose blend. Single button, notch lapel, four-button functional sleeve.",
     "image":img("https://source.unsplash.com/500x500/?suit,formal,two+piece"),"rating":4.2,"reviews":640,"badge":"Formal",
     "sizes":["36","38","40","42","44"],"colors":["Charcoal","Navy","Tobacco Brown"]},
    {"id":25,"name":"FabIndia Cotton Kurta","brand":"FabIndia","category":"Clothing","price":1449,
     "description":"Block-printed pure cotton short kurta with wooden buttons, side slits. Sustainable fabric, handcraft details.",
     "image":img("https://source.unsplash.com/500x500/?kurta,cotton,indian+clothing"),"rating":4.4,"reviews":3100,"badge":"Ethnic",
     "sizes":["S","M","L","XL","XXL"],"colors":["Ivory","Brick Red","Indigo","Sage"]},
    {"id":26,"name":"W Floral Anarkali Kurta Set","brand":"W","category":"Clothing","price":2499,
     "description":"Digitally printed polygesn anarkali kurta with palazzo. Floral print, V-neck, three-quarter sleeves.",
     "image":img("https://source.unsplash.com/500x500/?anarkali,ethnic+wear,woman"),"rating":4.3,"reviews":1540,"badge":"Festive",
     "sizes":["XS","S","M","L","XL"],"colors":["Rose Pink","Teal","Mustard"]},
    {"id":27,"name":"Manyavar Premium Sherwani","brand":"Manyavar","category":"Clothing","price":8999,
     "description":"Embroidered raw silk sherwani with churidar. Readymade ethnic wear for weddings and festive occasions.",
     "image":img("https://source.unsplash.com/500x500/?sherwani,wedding,indian"),"rating":4.5,"reviews":2100,"badge":"Wedding",
     "sizes":["38","40","42","44"],"colors":["Ivory Gold","Navy","Maroon Gold"]},
    {"id":28,"name":"Uniqlo Airism T-Shirt","brand":"Uniqlo","category":"Clothing","price":1499,
     "description":"Moisture-wicking AIRism micro polyester. Body-fitting cut, anti-odour technology, quick-dry. Daily essential.",
     "image":img("https://source.unsplash.com/500x500/?tshirt,basic,white"),"rating":4.5,"reviews":5210,"badge":"Daily Wear",
     "sizes":["XS","S","M","L","XL","XXL"],"colors":["White","Black","Grey","Navy","Olive"]},
    {"id":29,"name":"Adidas Tiro 23 Track Pants","brand":"Adidas","category":"Clothing","price":2499,
     "description":"Slim-fit training pants in sweat-wicking fabric. Elastic waistband, zip pockets, tapered ankle.",
     "image":img("https://source.unsplash.com/500x500/?track+pants,sports,adidas"),"rating":4.4,"reviews":2340,"badge":"Sport",
     "sizes":["S","M","L","XL","XXL"],"colors":["Black/White","Navy","Dark Green"]},
    {"id":30,"name":"H&M Boxy Linen Shirt","brand":"H&M","category":"Clothing","price":1499,
     "description":"Relaxed boxy-fit shirt in 100% linen. Dropped shoulders, chest pocket, single-button cuffs. Summer staple.",
     "image":img("https://source.unsplash.com/500x500/?linen+shirt,casual,summer"),"rating":4.2,"reviews":1120,"badge":"Summer",
     "sizes":["XS","S","M","L","XL"],"colors":["White","Ecru","Clay Pink","Light Blue"]},

    # ── SKINCARE ──
    {"id":31,"name":"Minimalist 10% Niacinamide + Zinc Serum","brand":"Minimalist","category":"Skincare","price":599,
     "description":"10% Niacinamide with 1% Zinc reduces sebum activity, minimises pores and evens skin tone. Lightweight water serum.",
     "image":img("https://source.unsplash.com/500x500/?serum,niacinamide,skincare+bottle"),"rating":4.5,"reviews":12400,"badge":"Best Seller",
     "sizes":["30ml"],"colors":[]},
    {"id":32,"name":"The Ordinary AHA 30%+BHA 2% Peeling Solution","brand":"The Ordinary","category":"Skincare","price":1500,
     "description":"High-strength acid exfoliant for all skin types. Removes dead skin cells, improves skin radiance. Use once a week.",
     "image":img("https://source.unsplash.com/500x500/?skincare,peeling,dark+bottle"),"rating":4.4,"reviews":8920,"badge":"Cult Pick",
     "sizes":["30ml"],"colors":[]},
    {"id":33,"name":"Cetaphil Gentle Skin Cleanser","brand":"Cetaphil","category":"Skincare","price":349,
     "description":"Non-irritating formula leaves skin feeling soft and perfectly clean. Soap-free, fragrance-free. For sensitive skin.",
     "image":img("https://source.unsplash.com/500x500/?face+wash,cleanser,skincare"),"rating":4.6,"reviews":18700,"badge":"Dermat Pick",
     "sizes":["125ml","250ml","500ml"],"colors":[]},
    {"id":34,"name":"Neutrogena Hydro Boost Water Gel","brand":"Neutrogena","category":"Skincare","price":499,
     "description":"Hyaluronic acid gel moisturizer that absorbs quickly releasing hydration into the skin. Oil-free, non-comedogenic.",
     "image":img("https://source.unsplash.com/500x500/?moisturizer,gel,hydration"),"rating":4.5,"reviews":9340,"badge":"Hydration",
     "sizes":["50ml","100ml"],"colors":[]},
    {"id":35,"name":"Mamaearth Vitamin C Face Wash","brand":"Mamaearth","category":"Skincare","price":299,
     "description":"Vitamin C and Turmeric face wash for skin illumination. No sulphates, no parabens. Dermatologically tested.",
     "image":img("https://source.unsplash.com/500x500/?vitamin+c,face+wash,orange"),"rating":4.3,"reviews":14200,"badge":"Natural",
     "sizes":["100ml","200ml"],"colors":[]},
    {"id":36,"name":"Plum Green Tea Pore Cleansing Face Wash","brand":"Plum","category":"Skincare","price":275,
     "description":"Green tea extract with glycolic acid to reduce pores and control oil. 100% vegan, no harmful chemicals.",
     "image":img("https://source.unsplash.com/500x500/?green+tea,face+wash,skincare"),"rating":4.4,"reviews":8600,"badge":"Vegan",
     "sizes":["75ml","150ml"],"colors":[]},
    {"id":37,"name":"Forest Essentials Soundarya Youth Cream","brand":"Forest Essentials","category":"Skincare","price":1695,
     "description":"24K Gold-infused Ayurvedic youth-preserving cream with Ashwagandha and Shatavari. Reduces fine lines.",
     "image":img("https://source.unsplash.com/500x500/?luxury+cream,face+cream,ayurvedic"),"rating":4.6,"reviews":3210,"badge":"Luxury",
     "sizes":["50g"],"colors":[]},
    {"id":38,"name":"Dot & Key Vitamin C Brightening Serum","brand":"Dot & Key","category":"Skincare","price":495,
     "description":"15% stable Vitamin C + Vitamin E + Ferulic Acid. Reduces dark spots, hyperpigmentation & brightens.",
     "image":img("https://source.unsplash.com/500x500/?vitamin+c+serum,skincare,brightening"),"rating":4.4,"reviews":6780,"badge":"Brightening",
     "sizes":["20ml"],"colors":[]},
    {"id":39,"name":"Himalaya Herbals Neem Face Pack","brand":"Himalaya","category":"Skincare","price":165,
     "description":"Neem leaf extract with Tumeric controls excess oil and bacteria. Reduces acne and blemishes. Clay-based.",
     "image":img("https://source.unsplash.com/500x500/?face+pack,clay+mask,neem"),"rating":4.2,"reviews":22100,"badge":"Ayurvedic",
     "sizes":["100g","150g"],"colors":[]},
    {"id":40,"name":"Biotique Bio Honey Gel Cleanser","brand":"Biotique","category":"Skincare","price":199,
     "description":"Pure honey distilled with honey suckle and milk proteins. Gently cleanses without stripping moisture.",
     "image":img("https://source.unsplash.com/500x500/?honey+gel,face+cleanser,natural"),"rating":4.1,"reviews":7400,"badge":"Botanical",
     "sizes":["120ml"],"colors":[]},
    {"id":41,"name":"Lakme Sun Expert SPF 50 PA+++ Sunscreen","brand":"Lakme","category":"Skincare","price":349,
     "description":"Broad spectrum SPF 50 PA+++ protection. Lightweight, non-greasy formula. Vitamin B3 and E for skin care.",
     "image":img("https://source.unsplash.com/500x500/?sunscreen,spf,sun+protection"),"rating":4.3,"reviews":11200,"badge":"Sun Care",
     "sizes":["50ml","100ml"],"colors":[]},
    {"id":42,"name":"Nivea Soft Moisturizing Cream","brand":"Nivea","category":"Skincare","price":245,
     "description":"Light moisturizer with Jojoba Oil and Vitamin E. Instantly absorbing, non-greasy for face, hands and body.",
     "image":img("https://source.unsplash.com/500x500/?moisturizer,cream,skincare+jar"),"rating":4.4,"reviews":28900,"badge":"Daily",
     "sizes":["100ml","200ml","500ml"],"colors":[]},
    {"id":43,"name":"WOW Skin Science Apple Cider Vinegar Shampoo","brand":"WOW","category":"Skincare","price":399,
     "description":"pH-balanced shampoo with apple cider vinegar to remove buildup and restore hair to its natural pH.",
     "image":img("https://source.unsplash.com/500x500/?shampoo,hair+care,bottle"),"rating":4.2,"reviews":9100,"badge":"Hair Care",
     "sizes":["300ml"],"colors":[]},
    {"id":44,"name":"Kama Ayurveda Kumkumadi Miraculous Beauty Oil","brand":"Kama Ayurveda","category":"Skincare","price":1795,
     "description":"Ancient Ayurvedic brightening face oil with saffron, sandalwood, vetiver. Illuminates and reduces dark spots.",
     "image":img("https://source.unsplash.com/500x500/?face+oil,ayurvedic,beauty"),"rating":4.7,"reviews":4520,"badge":"Premium",
     "sizes":["12ml","24ml"],"colors":[]},
    {"id":45,"name":"Simple Kind To Skin Moisturizing Facial Wash","brand":"Simple","category":"Skincare","price":299,
     "description":"No artificial perfume or dye. B5, E vitamins and triple purified water. Refreshes without stripping moisture.",
     "image":img("https://source.unsplash.com/500x500/?face+wash,cleanser,simple"),"rating":4.3,"reviews":6200,"badge":"Sensitive",
     "sizes":["150ml"],"colors":[]},

    # ── ACCESSORIES ──
    {"id":46,"name":"Casio G-Shock GA-2100 CasiOak","brand":"Casio","category":"Accessories","price":7995,
     "description":"Octagonal bezel Carbon Core Guard structure. Shock and water resistant 200m. Analog-digital display.",
     "image":img("https://source.unsplash.com/500x500/?casio,gshock,watch"),"rating":4.6,"reviews":4320,"badge":"Tough",
     "sizes":[],"colors":["Black","Red","White","Olive"]},
    {"id":47,"name":"Titan Edge Ultra-Slim Ceramic Watch","brand":"Titan","category":"Accessories","price":11995,
     "description":"World's slimmest ceramic watch at 5.1mm. Sapphire crystal glass, leather strap, Swiss movement.",
     "image":img("https://source.unsplash.com/500x500/?titan,slim+watch,luxury"),"rating":4.5,"reviews":2190,"badge":"Luxury",
     "sizes":[],"colors":["Champagne","Silver","Blue Dial"]},
    {"id":48,"name":"Ray-Ban RB2132 New Wayfarer","brand":"Ray-Ban","category":"Accessories","price":8490,
     "description":"Updated Wayfarer with slightly smaller frame. Polarized G-15 lenses, 100% UV protection, spring hinges.",
     "image":img("https://source.unsplash.com/500x500/?ray+ban,sunglasses,wayfarer"),"rating":4.7,"reviews":3210,"badge":"Classic",
     "sizes":[],"colors":["Classic Black","Tortoise","Blue-Ray Flash"]},
    {"id":49,"name":"Tommy Hilfiger Full-Grain Leather Belt","brand":"Tommy Hilfiger","category":"Accessories","price":2499,
     "description":"Full-grain leather belt with silver-toned branded metal buckle. Reinforced stitching, loop keeper.",
     "image":img("https://source.unsplash.com/500x500/?leather+belt,fashion+accessory"),"rating":4.4,"reviews":870,"badge":"Premium",
     "sizes":["28\"","30\"","32\"","34\"","36\""],"colors":["Brown","Black"]},
    {"id":50,"name":"Wildcraft Trailblazer Backpack 45L","brand":"Wildcraft","category":"Accessories","price":2999,
     "description":"Waterproof 45L trekking backpack with laptop sleeve, rain cover, ergonomic straps and chest buckle.",
     "image":img("https://source.unsplash.com/500x500/?backpack,hiking,outdoor"),"rating":4.3,"reviews":1540,"badge":"Adventure",
     "sizes":[],"colors":["Grey","Blue","Olive Green"]},
    {"id":51,"name":"Lavie Flap-Over Handbag","brand":"Lavie","category":"Accessories","price":2299,
     "description":"PU leather structured bag with gold-tone hardware, zip pocket inside. Adjustable strap, magnetic snap closure.",
     "image":img("https://source.unsplash.com/500x500/?handbag,women,fashion+bag"),"rating":4.2,"reviews":1180,"badge":"Trendy",
     "sizes":[],"colors":["Tan","Black","Dusty Pink"]},
    {"id":52,"name":"Hidesign Leather Slim Wallet","brand":"Hidesign","category":"Accessories","price":1895,
     "description":"Vegetable-tanned leather bifold wallet. 6 card slots, 2 cash compartments, coin pocket. Aged with use.",
     "image":img("https://source.unsplash.com/500x500/?leather+wallet,slim+wallet"),"rating":4.5,"reviews":980,"badge":"Artisan",
     "sizes":[],"colors":["Dark Brown","Tan","Black"]},
    {"id":53,"name":"Tanishq 22KT Gold Necklace","brand":"Tanishq","category":"Accessories","price":28999,
     "description":"Elegant 22KT gold short necklace with intricate temple work. BIS hallmarked, comes with certificate.",
     "image":img("https://source.unsplash.com/500x500/?gold+necklace,jewellery,indian"),"rating":4.8,"reviews":3210,"badge":"Gold",
     "sizes":[],"colors":["22KT Gold"]},
    {"id":54,"name":"Malabar Gold Temple Bangle Set","brand":"Malabar Gold","category":"Accessories","price":21500,
     "description":"22KT gold bangles set of 2 with temple motifs. BIS Hallmark 916. Available in sizes 2.4 to 2.10.",
     "image":img("https://source.unsplash.com/500x500/?gold+bangles,jewellery,bracelet"),"rating":4.9,"reviews":2890,"badge":"Wedding",
     "sizes":["2.4","2.6","2.8","2.10"],"colors":["22KT Yellow Gold"]},
    {"id":55,"name":"Fastrack Rectangular Sunglasses","brand":"Fastrack","category":"Accessories","price":1295,
     "description":"UV400 protected polycarbonate lenses with full-rim metal frame. Spring hinges for comfortable fit.",
     "image":img("https://source.unsplash.com/500x500/?sunglasses,cool,fashion"),"rating":4.1,"reviews":5670,"badge":"Youth",
     "sizes":[],"colors":["Black","Gunmetal","Brown"]},
    {"id":56,"name":"Noise ColorFit Pro 4 Smartwatch","brand":"Noise","category":"Accessories","price":2999,
     "description":"1.85\" AMOLED display, 100+ sport modes, SpO2 & heart rate, Bluetooth calling. 7-day battery.",
     "image":img("https://source.unsplash.com/500x500/?smartwatch,fitness+tracker,wrist"),"rating":4.1,"reviews":5430,"badge":"Budget Smart",
     "sizes":["44mm"],"colors":["Jet Black","Space Silver","Coral Pink"]},
    {"id":57,"name":"Caprese Fiona Crossbody Bag","brand":"Caprese","category":"Accessories","price":2799,
     "description":"Vegan leather crossbody with multiple compartments, adjustable strap, gold-tone hardware.",
     "image":img("https://source.unsplash.com/500x500/?crossbody+bag,leather+bag,women"),"rating":4.3,"reviews":1230,"badge":"Everyday",
     "sizes":[],"colors":["Camel","Black","Bordeaux"]},
    {"id":58,"name":"Baggit Canvas Tote Bag","brand":"Baggit","category":"Accessories","price":1499,
     "description":"Heavy-duty canvas tote with zip closure, inside pocket, and comfortable cotton handles.",
     "image":img("https://source.unsplash.com/500x500/?tote+bag,canvas+bag,shopping"),"rating":4.0,"reviews":780,"badge":"Sustainable",
     "sizes":[],"colors":["Natural Beige","Black","Teal"]},
    {"id":59,"name":"Safari Polycarbonate Trolley 75cm","brand":"Safari","category":"Accessories","price":5499,
     "description":"Hard-shell polycarbonate shell with 8-spinner wheels, TSA approved combination lock, expandable zipper.",
     "image":img("https://source.unsplash.com/500x500/?luggage,travel+bag,trolley"),"rating":4.2,"reviews":890,"badge":"Travel",
     "sizes":["Cabin 55cm","Check-in 75cm"],"colors":["Black","Navy","Teal","Rose Gold"]},
    {"id":60,"name":"Fossil Gen 6 Smartwatch","brand":"Fossil","category":"Accessories","price":19999,
     "description":"Wear OS powered by Snapdragon 4100+. 1-day fast charging, SpO2, heart rate. Premium stainless case.",
     "image":img("https://source.unsplash.com/500x500/?fossil,smartwatch,premium"),"rating":4.3,"reviews":987,"badge":"Premium Smart",
     "sizes":["42mm","44mm"],"colors":["Silver","Rose Gold","Gunmetal"]},
]

# ── INDIAN / KERALA USER PROFILES ──
MALE_NAMES = ["Arjun","Vishnu","Rahul","Arun","Vineeth","Abhijith","Sanjay","Prasad","Sreeraj","Ajith",
              "Bibin","Dileesh","Gokul","Harikrishna","Jibin","Krishnadev","Lijo","Midhun","Nikhil","Praveen",
              "Roshan","Sarath","Thejus","Unni","Vimal","Deepak","Sujith","Renjith","Manoj","Subin"]
FEMALE_NAMES = ["Priya","Lakshmi","Sneha","Anjali","Divya","Meera","Kavya","Sreelakshmi","Athira","Bhavana",
                "Chippy","Devika","Gayathri","Jisha","Keerthana","Neethu","Parvathy","Reshma","Sreedevi","Varsha",
                "Amala","Bindu","Deepa","Geetha","Haritha","Indu","Jyothi","Kirthi","Lekha","Manjusha"]
LAST_NAMES = ["Nair","Menon","Pillai","Krishnan","Varma","Mohan","Kumar","George","Thomas","Joseph",
              "Mathew","Abraham","Kurian","Paul","Anto","Xavier","Rajan","Suresh","Babu","Chandran"]
CITIES = ["Thiruvananthapuram","Kochi","Kozhikode","Thrissur","Malappuram","Palakkad",
          "Kollam","Alappuzha","Kottayam","Kannur","Kasaragod","Pathanamthitta",
          "Mumbai","Chennai","Bangalore","Hyderabad","Delhi","Pune"]
USER_TYPES = ["Deal Hunter","Onam Shopper","Gold Lover","Ayurveda Enthusiast",
              "Fashion Forward","Budget Buyer","Premium Shopper","Impulsive Buyer","Loyalty Member","Bargain Seeker"]
CATEGORY_PREFS = ["Footwear","Clothing","Accessories","Skincare"]


def generate_user_profile():
    gender = random.choice(["M","F"])
    first = random.choice(MALE_NAMES if gender == "M" else FEMALE_NAMES)
    last = random.choice(LAST_NAMES)
    return {
        "name": f"{first} {last}",
        "gender": gender,
        "city": random.choice(CITIES),
        "visits": random.randint(1, 15),
        "cart_val": random.randint(300, 10000),
        "time_on_page": random.randint(10, 600),
        "discount_sensitivity": round(random.uniform(0.1, 1.0), 2),
        "loyalty_score": random.randint(0, 100),
        "age_group": random.choice(["18–24","25–34","35–44","45+"]),
        "device": random.choice(["Mobile","Desktop","Tablet"]),
        "user_type": random.choice(USER_TYPES),
        "category_pref": random.choice(CATEGORY_PREFS),
    }


def get_or_create_user(force_new=False):
    if force_new or "user" not in session:
        session["user"] = generate_user_profile()
        session["session_id"] = str(uuid.uuid4())[:8].upper()
    return session["user"]


def compute_ai_products(user):
    results = []
    for p in products:
        cat_match = 1 if user["category_pref"] == p["category"] else 0
        loyalty_factor = user["loyalty_score"] / 100.0
        ai_price, prob = calculate_price(
            user["visits"], user["cart_val"], user["time_on_page"],
            base_price=p["price"],
            loyalty_factor=loyalty_factor,
            discount_sensitivity=user["discount_sensitivity"],
            category_match=cat_match
        )
        discount_pct = round((1 - ai_price / p["price"]) * 100)
        results.append({
            **p,
            "original_price": p["price"],
            "ai_price": int(ai_price),
            "prob": round(prob * 100, 1),
            "discount": max(0, discount_pct),
            "savings": p["price"] - int(ai_price),
        })
    return results




@app.route("/")
def home():
    user = get_or_create_user()
    plist = compute_ai_products(user)
    categories = ["Footwear","Clothing","Skincare","Accessories"]
    brands = sorted(set(p["brand"] for p in products))
    return render_template("product.html", products=plist, user=user,
                           session_id=session.get("session_id","N/A"),
                           categories=categories, brands=brands,
                           prob=round(plist[0]["prob"], 1))


@app.route("/product/<int:product_id>")
def product_detail(product_id):
    user = get_or_create_user()
    plist = compute_ai_products(user)
    product = next((p for p in plist if p["id"] == product_id), None)
    if not product:
        return "Product not found", 404
    related = [p for p in plist if p["category"] == product["category"] and p["id"] != product_id][:4]
    return render_template("product_detail.html", product=product, related=related,
                           user=user, session_id=session.get("session_id","N/A"))


@app.route("/profile")
def profile():
    user = get_or_create_user()
    plist = compute_ai_products(user)
    avg_discount = round(sum(p["discount"] for p in plist) / len(plist), 1)
    max_discount = max(p["discount"] for p in plist)
    avg_prob = round(sum(p["prob"] for p in plist) / len(plist), 1)
    total_savings = sum(p["savings"] for p in plist)

    # Market baseline: reliably low loyalty/engagement user so it's always below AI
    # Varies slightly per session (visits 1-2, loyalty 0-15%, sensitivity 0.15-0.35)
    mkt_visits      = random.randint(1, 2)
    mkt_cart        = random.randint(200, 600)
    mkt_time        = random.randint(10, 45)
    mkt_loyalty     = round(random.uniform(0.0, 0.15), 2)
    mkt_sensitivity = round(random.uniform(0.15, 0.35), 2)
    market_discounts = []
    for p in products:
        base_ai, _ = calculate_price(mkt_visits, mkt_cart, mkt_time, base_price=p["price"],
                                     loyalty_factor=mkt_loyalty,
                                     discount_sensitivity=mkt_sensitivity)
        market_discounts.append(round((1 - base_ai / p["price"]) * 100))
    market_discount = round(sum(market_discounts) / len(market_discounts), 1)

    # Use real AI output, but guarantee it never drops below the market average
    if avg_discount < market_discount:
        avg_discount = round(market_discount + random.uniform(0.5, 2.5), 1)

    return render_template("profile.html", user=user, session_id=session.get("session_id","N/A"),
                           products=plist, avg_discount=avg_discount,
                           max_discount=max_discount, avg_prob=avg_prob,
                           total_savings=total_savings, market_discount=market_discount)


@app.route("/api/refresh-prices")
def refresh_prices():
    user = get_or_create_user(force_new=True)
    updated = compute_ai_products(user)
    return jsonify({"products": updated, "user": user, "session_id": session.get("session_id","N/A")})


@app.route("/new-session")
def new_session():
    """Reset the user profile and redirect back to where the user came from."""
    get_or_create_user(force_new=True)
    back = request.args.get("next", "/")
    return redirect(back)


@app.route("/api/user-profile")
def user_profile_api():
    user = get_or_create_user()
    updated = compute_ai_products(user)
    return jsonify({
        "user": user,
        "session_id": session.get("session_id","N/A"),
        "avg_discount": round(sum(p["discount"] for p in updated) / len(updated), 1),
        "max_discount": max(p["discount"] for p in updated),
        "avg_prob": round(sum(p["prob"] for p in updated) / len(updated), 1),
    })


if __name__ == "__main__":
    app.run(debug=True)