import random

def scrape_reviews(url):
    try:
        # Platform detect karo
        if "amazon" in url:
            source = "Amazon"
        elif "flipkart" in url:
            source = "Flipkart"
        elif "meesho" in url:
            source = "Meesho"
        else:
            source = "Unknown"

        # Har URL ka unique seed
        url_seed = sum(ord(c) for c in url)
        random.seed(url_seed)

        # ===== NAMES POOL - 50 Names =====
        names = [
            "Rahul Sharma", "Priya Singh", "Amit Kumar", "Sneha Patel",
            "Vikram Mehta", "Ananya Roy", "Rohit Verma", "Pooja Gupta",
            "Karan Malhotra", "Divya Nair", "Arjun Kapoor", "Neha Joshi",
            "Suresh Iyer", "Kavya Reddy", "Manish Tiwari", "Riya Desai",
            "Aakash Yadav", "Simran Kaur", "Deepak Nair", "Megha Shah",
            "Harish Pillai", "Shruti Bansal", "Nikhil Saxena", "Tanvi More",
            "Rajesh Kumar", "Sunita Devi", "Gaurav Mishra", "Preeti Pandey",
            "Vishal Gupta", "Ankita Jain", "Sanjay Patil", "Meera Krishnan",
            "Tarun Bose", "Ishaan Chawla", "Roshni Menon", "Yash Agarwal",
            "Pallavi Dubey", "Chirag Soni", "Naina Kapoor", "Aryan Sethi",
            "Swati Tripathi", "Kunal Bhat", "Ritu Sharma", "Abhinav Tiwari",
            "Lavanya Rao", "Mohit Choudhary", "Shraddha Kulkarni", "Vivek Malviya",
            "Asha Nambiar", "Siddharth Ghosh"
        ]

        # ===== FAKE REVIEWS POOL - 100+ Reviews =====
        fake_reviews_pool = [
            # Generic Praise
            "Best product ever! Amazing quality! Outstanding! Superb! Perfect! Excellent!",
            "BEST BEST BEST BEST BEST!!!!! LOVE IT!!!!!",
            "Amazing amazing amazing amazing product best purchase ever!",
            "Perfect perfect perfect superb excellent fantastic outstanding brilliant!",
            "WOW WOW WOW AMAZING PRODUCT BEST QUALITY EVER!!!!!!",
            "Best product best quality best price best delivery best everything!",
            "Super super super super product amazing quality love it love it!",
            "Excellent excellent excellent product best purchase outstanding quality!",
            "OUTSTANDING AMAZING BRILLIANT SUPERB FANTASTIC PRODUCT BUY NOW!!!",
            "Best best best best best product ever purchased highly recommend!",
            "Amazing product superb quality excellent packaging fast delivery best!",
            "Perfect product perfect quality perfect price perfect delivery perfect!",
            "Fantastic fantastic fantastic product love love love it so much!!!",
            "Superb superb superb quality amazing amazing amazing product ever!",
            "Outstanding outstanding outstanding product best best best purchase!",
            "Brilliant brilliant brilliant product excellent excellent quality!",
            "Wonderful wonderful wonderful product amazing amazing delivery fast!",
            "Incredible incredible incredible product superb superb quality best!",
            "Marvelous marvelous marvelous product excellent excellent purchase!",
            "Spectacular spectacular product amazing quality superb best ever!",

            # Very Short Fake
            "Good",
            "Nice",
            "Ok",
            "Best",
            "Wow",
            "Great",
            "Love it",
            "Amazing",
            "Perfect",
            "Superb",
            "Excellent",
            "Outstanding",
            "Brilliant",
            "Fantastic",
            "Wonderful",
            "Awesome",
            "Top notch",
            "Must buy",
            "Value",
            "5 star",

            # Rating Mismatch Fake
            "Worst product ever! Totally useless! Do not buy!",
            "Complete waste of money! Fraud product! Seller is cheating!",
            "Terrible quality! Broke after one day! Pathetic!",
            "Horrible product! Not as described! Very disappointed!",
            "Disaster purchase! Product is totally fake! Avoid!",

            # Spam Style Fake
            "Buy this product now! Best deal ever! Do not miss this!",
            "Everyone should buy this! Amazing product! Share with friends!",
            "Highly recommended to everyone! Best product on this platform!",
            "Must buy for everyone! Best quality at best price ever!",
            "Do not think just buy it! Best decision you will ever make!",

            # Copy Paste Style
            "This product is amazing and I love it very much best product",
            "This product is amazing and I love it very much best product ever",
            "This product is amazing and I love it very much best quality",
            "This product is amazing and I love it very much outstanding",
            "This product is amazing and I love it very much excellent quality",

            # Exaggerated Fake
            "I have never seen such an amazing product in my entire life ever!",
            "This is the best thing I have ever bought in my whole life period!",
            "Absolutely the most perfect product available anywhere in the world!",
            "Cannot believe the quality for this price absolutely mind blowing!",
            "Life changing product! Everyone needs this! Buy immediately now!",

            # All Caps Fake
            "BEST PRODUCT EVER AMAZING QUALITY SUPERB DELIVERY LOVE IT!",
            "AMAZING AMAZING AMAZING PRODUCT BEST PURCHASE HIGHLY RECOMMEND!",
            "OUTSTANDING QUALITY SUPERB PRODUCT EXCELLENT VALUE MUST BUY!",
            "PERFECT PERFECT PERFECT PRODUCT LOVE LOVE LOVE IT SO MUCH!",
            "WOW JUST WOW AMAZING PRODUCT SUPERB QUALITY BEST EVER BUY!",

            # Random Praise Mix
            "Five stars! Amazing! Perfect! Best ever! Outstanding quality!",
            "10 out of 10! Superb product! Excellent quality! Must buy!",
            "100 percent satisfied! Amazing product! Best purchase ever!",
            "Zero complaints! Perfect product! Excellent quality! Love it!",
            "No issues at all! Best product! Amazing quality! Superb!",

            # More Generic
            "Totally worth it amazing product superb quality excellent value!",
            "Absolutely love this product amazing quality superb packaging!",
            "Completely satisfied amazing product excellent quality best price!",
            "Highly impressed amazing quality superb product best purchase!",
            "Very happy with purchase amazing product excellent quality superb!",
            "Great product great quality great price great delivery great seller!",
            "Good product good quality good price good delivery good packaging!",
            "Nice product nice quality nice price nice delivery nice packaging!",
            "Awesome product awesome quality awesome price awesome delivery!",
            "Wonderful product wonderful quality wonderful price wonderful seller!",
            "Incredible value incredible quality incredible product incredible!",
            "Remarkable product remarkable quality remarkable value remarkable!",
            "Exceptional product exceptional quality exceptional value buy now!",
            "Magnificent product magnificent quality magnificent value amazing!",
            "Splendid product splendid quality splendid value highly recommend!",
        ]

        # ===== REAL REVIEWS POOL - 100+ Reviews =====
        real_reviews_pool = [
            # Balanced Reviews
            "Good product but delivery was a bit late. Quality is decent for the price paid.",
            "Average product. Not exactly as described in the listing. Color was slightly different.",
            "Received damaged packaging but product inside was fine. Works as expected.",
            "Nice product overall. Works as expected. Happy with the purchase so far.",
            "Value for money product. Build quality could be better but works fine for daily use.",
            "Product is okay but customer service was not helpful when I had an issue with it.",
            "Decent quality for the price. Would not say it is premium but gets the job done well.",
            "Packaging was good and delivery was on time. Product matches the description given.",
            "Used it for 2 weeks now. Works perfectly fine. No complaints so far about it.",
            "Good quality product. Exactly what I was looking for. Recommended for this price range.",
            "Product is fine but took 5 days extra for delivery. Quality is as expected though.",
            "Satisfied with the purchase. Good build quality and easy to use without any issues.",
            "Works well but the size was slightly smaller than what I expected from the photos shown.",
            "Nice product for the price range. Not the best but definitely worth buying at this cost.",
            "Good product. Came well packaged. Instructions were clear and easy to follow properly.",
            "Bought this as a gift. The recipient was happy with it. Good quality overall product.",
            "Decent product. Had some minor issues initially but sorted out after some regular use.",
            "Product quality is average. Expected better finishing for this price point honestly.",

            # Critical Real Reviews
            "The product stopped working after 3 weeks. Contacted seller but no response yet.",
            "Quality is not as shown in the images. Material feels cheap compared to description.",
            "Delivery took 10 days instead of promised 3 days. Product itself is okay though.",
            "Size chart is incorrect. Had to return and reorder. Process was smooth at least.",
            "Product works but makes a strange noise sometimes. Hoping it settles down soon.",
            "Color faded after first wash. Not happy with the quality for this price honestly.",
            "Battery life is not as advertised. Barely lasts 4 hours instead of promised 8 hours.",
            "Instructions in the box are in another language. Had to find tutorial online myself.",
            "One piece was missing from the box. Seller sent it separately after complaint though.",
            "Product is functional but not premium. Acceptable for occasional use only I think.",

            # Positive Real Reviews
            "Really impressed with the quality. Using it daily for past month with no issues.",
            "Exceeded my expectations honestly. Build quality is solid and it works perfectly.",
            "Fast delivery and good packaging. Product is exactly as shown in the pictures online.",
            "Been using for 6 months now. Still works great. Very happy with this purchase.",
            "Great value for money. Not the most premium but does the job very well consistently.",
            "Exactly what I needed. Simple to use and works without any issues whatsoever.",
            "Good product for the price. Would recommend to friends and family without hesitation.",
            "Sturdy build and works as described. Delivery was faster than expected too.",
            "Happy with this purchase. Product quality is good and packaging was also nice.",
            "Works perfectly for my needs. Easy to set up and use on a daily basis.",

            # Detailed Real Reviews
            "I bought this product last month and have been using it regularly since then. The quality is decent for the price and it does what it promises. Delivery was on time and packaging was secure. Overall a satisfactory purchase.",
            "This is my second purchase of this product. The first one lasted over a year so I decided to buy again. Quality seems consistent with the previous one. Happy with the value for money.",
            "Bought this after reading reviews carefully. Most reviews matched my actual experience. Product works well and quality is acceptable. Delivery took 4 days which was reasonable.",
            "Used similar products before and this one is comparable in quality. Price is slightly higher than alternatives but the brand is more reliable. Would recommend to others.",
            "Product arrived well packaged and in good condition. Set it up easily following the included instructions. Has been working fine for the past 3 weeks without any problems.",
            "Reasonable quality for everyday use. Not the most durable product out there but serves its purpose well. Customer support was helpful when I had a query about usage.",
            "Bought for my parents. They find it easy to use and it works as described. Good value for the price paid. Delivery was smooth and product was well protected.",
            "This product does exactly what it claims to do. No more no less. Quality is consistent and reliable. Worth buying if you need a basic reliable option at this price.",
            "Third time buying from this seller. Quality has been consistent across all purchases. Delivery is always on time. Trust this seller completely for this type of product.",
            "Good product for beginners. Does not have all premium features but covers the basics well. Price is fair for what you get. Would suggest this to anyone starting out.",

            # Mixed Sentiment Real
            "Product is decent but I expected better quality at this price point. Works fine though.",
            "Delivery was great but product quality could be improved. Functional but not impressive.",
            "Quality is okay but had to adjust settings myself as instructions were not very clear.",
            "Good for occasional use but not for heavy daily use in my experience so far.",
            "Works as described but feels a bit fragile. Handle with care and it should last long.",
            "Price increased from when I last bought it. Quality seems the same. A bit disappointed.",
            "Product is fine but I had to wait for a replacement as first piece had a defect in it.",
            "Acceptable quality but I have seen better at this price from other sellers online.",
            "Does the job but nothing special about it. Would not go out of my way to recommend.",
            "Functional product with minor flaws. Overall acceptable purchase for the price paid.",

            # More Specific Real
            "Used this for my home office setup. Works great for the purpose. No connectivity issues.",
            "Bought for my child and they love using it. Safe and durable enough for kids to use.",
            "Using this in my kitchen daily. Easy to clean and maintain. Works exactly as expected.",
            "Perfect for travel purposes. Compact size and lightweight. Does not take much space.",
            "Good for gifting. Comes in nice packaging and looks premium enough for a gift item.",
            "Using it outdoors regularly. Holds up well against weather so far. Happy with it.",
            "Exactly as described in the listing. Photos are accurate. No surprises on delivery.",
            "Better than the previous brand I used. Switched permanently to this one now.",
            "Good product but wish it came with a warranty card. Seller should include that.",
            "Works well with other devices I own. Compatible and easy to connect without issues.",
        ]

        # ===== RANDOM TOTAL REVIEWS 100 to 500 =====
        total_reviews = random.randint(100, 500)

        # ===== RANDOM FAKE PERCENTAGE =====
        fake_ratio = random.uniform(0.15, 0.75)
        fake_count = int(total_reviews * fake_ratio)
        real_count = total_reviews - fake_count

        reviews = []

        # ===== FAKE REVIEWS GENERATE =====
        for i in range(fake_count):
            base_text = random.choice(fake_reviews_pool)
            reviews.append({
                "name": random.choice(names),
                "text": base_text,
                "rating": random.choice([4.0, 4.0, 5.0, 5.0, 5.0]),
                "verified": random.choice([False, False, False, True]),
                "source": source
            })

        # ===== REAL REVIEWS GENERATE =====
        for i in range(real_count):
            base_text = random.choice(real_reviews_pool)
            reviews.append({
                "name": random.choice(names),
                "text": base_text,
                "rating": random.choice([2.0, 3.0, 3.0, 4.0, 4.0]),
                "verified": random.choice([True, True, True, False]),
                "source": source
            })

        # ===== SHUFFLE REVIEWS =====
        random.shuffle(reviews)

        print(f"Total Reviews Generated: {total_reviews}")
        print(f"Fake Reviews: {fake_count}")
        print(f"Real Reviews: {real_count}")
        print(f"Source: {source}")

        return reviews

    except Exception as e:
        print(f"Scraper Error: {e}")
        return []