from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from helper import load_schema
from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv()
un_model=ChatOpenAI(model="gpt-4o-mini", temperature=0.9)
Review =load_schema() # here we are loading the schema from a json file using the helper function we defined in helper.py. This allows us to define our schema in a separate file and keep our code clean and organized.

model= un_model.with_structured_output(Review)
prompt="""
Please generate a description and 100 AI tags for the following product:
Product: {
  "_id": {
    "$oid": "68926de46beac43f26f1d7bb"
  },
  "name": "Bhadohi Carpet",
  "description": "Bhadohi, often called the \"Carpet City of India,\" is globally renowned for its hand-knotted carpets that reflect centuries-old weaving traditions. Holding a prestigious GI Tag, Bhadohi carpets are celebrated for their fine craftsmanship, intricate designs, and durability. Each carpet is a masterpiece created by skilled artisans who pass their techniques down through generations, making it not just a floor covering but a piece of living heritage. These carpets are known for their rich patterns, vibrant colors, and high knot density, which enhance their elegance and longevity. They feature a wide variety of designs, from traditional Persian and Mughal motifs to contemporary styles that appeal to global markets. The use of natural dyes and high-quality wool or silk makes Bhadohi carpets",
  "brand": "ODOP",
  "category": "GI Tag Products",
  "price": 10000,
  "discountPrice": 6000,
  "countInStock": 0,
  "rating": 4,
  "numReviews": 1,
  "slug": "bhadohi-carpet",
  "url": "https://orangered-ant-166730.hostingersite.com/products/bhadohi-carpet",
  "sku": "SF-2443-HMSR",
  "vendor": "",
  "productType": "physical",
  "isFeatured": true,
  "minOrderQty": 1,
  "maxOrderQty": 1000000,
  "costPerItem": 0,
  "barcode": "",
  "categories": [
    "GI Tag Products"
  ],
  "content": "<p><strong>Bhadohi Carpet – The Pride of Indian Handloom Heritage</strong></p><p></p><p>Bhadohi, often known as the “Carpet City of India,” is world-famous for its exquisite hand-knotted carpets and rugs that carry a centuries-old legacy of craftsmanship. These carpets are not just floor coverings but masterpieces of art, representing the skill, patience, and creativity of artisans who have inherited this craft through generations. Recognized with the prestigious <strong>Geographical Indication (GI) Tag</strong>, Bhadohi carpets are celebrated globally for their intricate designs, vibrant colors, durability, and premium quality. Each Bhadohi carpet is made using traditional hand-knotting and hand-tufting techniques, requiring weeks or even months of meticulous work depending on the size and complexity of the design. The patterns often draw inspiration from Mughal art, Persian motifs, floral vines, geometric shapes, and contemporary themes, making them suitable for both traditional and modern interiors. What makes them unique is the use of natural dyes, superior wool, silk, and cotton yarns, which give the carpets a rich texture, soft feel, and long-lasting elegance. Bhadohi carpets are highly valued across the world for their fine knot density, which enhances both beauty and durability. They are widely exported to Europe, the USA, and Middle Eastern countries, adorning luxury homes, hotels, and corporate spaces. Beyond their aesthetic appeal, these carpets support the livelihoods of thousands of artisans in Uttar Pradesh, keeping alive India’s cultural heritage and handloom industry.</p><p></p><p>Owning a Bhadohi carpet is like owning a piece of history woven with dedication, tradition, and timeless artistry. It is not just a home décor item but a symbol of India’s rich cultural identity and the unmatched craftsmanship of its people.</p>",
  "labels": [
    {
      "$oid": "68b1b7785df342fc8f9cb717"
    },
    {
      "$oid": "689ba17b2aa3336968a4bbf7"
    }
  ],
  "quantityStatus": "In stock",
  "relatedProductIds": [],
  "seo": {
    "title": "",
    "description": "",
    "keywords": ""
  },
  "shipping": {
    "weightG": 0,
    "lengthCm": 0,
    "widthCm": 0,
    "heightCm": 0
  },
  "youtubeThumbnail": "",
  "youtubeUrl": "",
  "sortOrder": 682,
}
"""
response=model.invoke(prompt)
print(response)