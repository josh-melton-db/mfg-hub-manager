CATEGORIES = {
    "Beer, Wine & Spirits": {
        "subcategories": ["Beer", "Wine", "Spirits", "Hard Seltzers", "Mixers", "Craft Beer", "Imported Beer", "Domestic Beer"],
        "products": {
            "Budweiser": [
                {"name": "Budweiser Original Lager", "unit": "bottle", "perishable": False, "subcategory": "Domestic Beer", "average_price": 1.99, "quantity": 1},
                {"name": "Bud Light", "unit": "can", "perishable": False, "subcategory": "Domestic Beer", "average_price": 1.79, "quantity": 1},
                {"name": "Budweiser Zero", "unit": "bottle", "perishable": False, "subcategory": "Domestic Beer", "average_price": 1.89, "quantity": 1},
                {"name": "Bud Light Seltzer", "unit": "can", "perishable": False, "subcategory": "Hard Seltzers", "average_price": 2.49, "quantity": 1},
                {"name": "Budweiser Select", "unit": "bottle", "perishable": False, "subcategory": "Domestic Beer", "average_price": 1.99, "quantity": 1},
                {"name": "Bud Light Lime", "unit": "bottle", "perishable": False, "subcategory": "Domestic Beer", "average_price": 1.89, "quantity": 1},
                {"name": "Budweiser Copper Lager", "unit": "bottle", "perishable": False, "subcategory": "Domestic Beer", "average_price": 2.29, "quantity": 1},
                {"name": "Bud Light Platinum", "unit": "can", "perishable": False, "subcategory": "Domestic Beer", "average_price": 2.19, "quantity": 1}
            ],
            "Jack Daniel's": [
                {"name": "Jack Daniel's Old No. 7", "unit": "bottle", "perishable": False, "subcategory": "Spirits", "average_price": 24.99, "quantity": 750},
                {"name": "Jack Daniel's Tennessee Honey", "unit": "bottle", "perishable": False, "subcategory": "Spirits", "average_price": 22.99, "quantity": 750},
                {"name": "Jack Daniel's Tennessee Fire", "unit": "bottle", "perishable": False, "subcategory": "Spirits", "average_price": 22.99, "quantity": 750},
                {"name": "Jack Daniel's Single Barrel", "unit": "bottle", "perishable": False, "subcategory": "Spirits", "average_price": 49.99, "quantity": 750},
                {"name": "Jack Daniel's Gentleman Jack", "unit": "bottle", "perishable": False, "subcategory": "Spirits", "average_price": 29.99, "quantity": 750},
                {"name": "Jack Daniel's Tennessee Apple", "unit": "bottle", "perishable": False, "subcategory": "Spirits", "average_price": 22.99, "quantity": 750},
                {"name": "Jack Daniel's Tennessee Rye", "unit": "bottle", "perishable": False, "subcategory": "Spirits", "average_price": 26.99, "quantity": 750},
                {"name": "Jack Daniel's Winter Jack", "unit": "bottle", "perishable": False, "subcategory": "Spirits", "average_price": 19.99, "quantity": 750}
            ],
            "Tito's": [
                {"name": "Tito's Handmade Vodka 750ml", "unit": "bottle", "perishable": False, "subcategory": "Spirits", "average_price": 19.99, "quantity": 750},
                {"name": "Tito's Handmade Vodka 1L", "unit": "bottle", "perishable": False, "subcategory": "Spirits", "average_price": 25.99, "quantity": 1000},
                {"name": "Tito's Handmade Vodka 1.75L", "unit": "bottle", "perishable": False, "subcategory": "Spirits", "average_price": 29.99, "quantity": 1750},
                {"name": "Tito's Handmade Vodka 375ml", "unit": "bottle", "perishable": False, "subcategory": "Spirits", "average_price": 12.99, "quantity": 375},
                {"name": "Tito's Handmade Vodka 200ml", "unit": "bottle", "perishable": False, "subcategory": "Spirits", "average_price": 7.99, "quantity": 200},
                {"name": "Tito's Handmade Vodka 50ml", "unit": "bottle", "perishable": False, "subcategory": "Spirits", "average_price": 2.99, "quantity": 50},
                {"name": "Tito's Gift Set", "unit": "pack", "perishable": False, "subcategory": "Spirits", "average_price": 24.99, "quantity": 1},
                {"name": "Tito's Party Pack", "unit": "pack", "perishable": False, "subcategory": "Spirits", "average_price": 34.99, "quantity": 1}
            ],
            "White Claw": [
                {"name": "White Claw Black Cherry", "unit": "can", "perishable": False, "subcategory": "Hard Seltzers", "average_price": 2.49, "quantity": 1},
                {"name": "White Claw Mango", "unit": "can", "perishable": False, "subcategory": "Hard Seltzers", "average_price": 2.49, "quantity": 1},
                {"name": "White Claw Lime", "unit": "can", "perishable": False, "subcategory": "Hard Seltzers", "average_price": 2.49, "quantity": 1},
                {"name": "White Claw Raspberry", "unit": "can", "perishable": False, "subcategory": "Hard Seltzers", "average_price": 2.49, "quantity": 1},
                {"name": "White Claw Variety Pack", "unit": "pack", "perishable": False, "subcategory": "Hard Seltzers", "average_price": 15.99, "quantity": 12},
                {"name": "White Claw Surge", "unit": "can", "perishable": False, "subcategory": "Hard Seltzers", "average_price": 2.99, "quantity": 1},
                {"name": "White Claw Pure", "unit": "can", "perishable": False, "subcategory": "Hard Seltzers", "average_price": 2.49, "quantity": 1},
                {"name": "White Claw Iced Tea", "unit": "can", "perishable": False, "subcategory": "Hard Seltzers", "average_price": 2.69, "quantity": 1}
            ]
        }
    },
    "Baking Supplies": {
        "subcategories": ["Flour", "Sugar", "Baking Mixes", "Spices", "Extracts", "Decorations", "Nuts & Seeds", "Baking Chocolate"],
        "products": {
            "Pillsbury": [
                {"name": "Pillsbury All Purpose Flour", "unit": "lb", "perishable": False, "subcategory": "Flour", "average_price": 2.99, "quantity": 5},
                {"name": "Pillsbury Best Bread Flour", "unit": "lb", "perishable": False, "subcategory": "Flour", "average_price": 3.49, "quantity": 5},
                {"name": "Pillsbury Self-Rising Flour", "unit": "lb", "perishable": False, "subcategory": "Flour", "average_price": 3.29, "quantity": 5},
                {"name": "Pillsbury Cake Mix Classic White", "unit": "box", "perishable": False, "subcategory": "Baking Mixes", "average_price": 1.99, "quantity": 1},
                {"name": "Pillsbury Brownie Mix", "unit": "box", "perishable": False, "subcategory": "Baking Mixes", "average_price": 2.29, "quantity": 1},
                {"name": "Pillsbury Pie Crust Mix", "unit": "box", "perishable": False, "subcategory": "Baking Mixes", "average_price": 2.49, "quantity": 1},
                {"name": "Pillsbury Gluten Free Flour Blend", "unit": "lb", "perishable": False, "subcategory": "Flour", "average_price": 5.99, "quantity": 3},
                {"name": "Pillsbury Cookie Mix", "unit": "box", "perishable": False, "subcategory": "Baking Mixes", "average_price": 2.79, "quantity": 1}
            ],
            "Betty Crocker": [
                {"name": "Betty Crocker Super Moist Cake Mix", "unit": "box", "perishable": False, "subcategory": "Baking Mixes", "average_price": 1.89, "quantity": 1},
                {"name": "Betty Crocker Brownie Mix Supreme", "unit": "box", "perishable": False, "subcategory": "Baking Mixes", "average_price": 2.19, "quantity": 1},
                {"name": "Betty Crocker Cookie Mix Sugar", "unit": "box", "perishable": False, "subcategory": "Baking Mixes", "average_price": 2.49, "quantity": 1},
                {"name": "Betty Crocker Muffin Mix Blueberry", "unit": "box", "perishable": False, "subcategory": "Baking Mixes", "average_price": 2.29, "quantity": 1},
                {"name": "Betty Crocker Bisquick Original", "unit": "box", "perishable": False, "subcategory": "Baking Mixes", "average_price": 3.99, "quantity": 40},
                {"name": "Betty Crocker Frosting Creamy Vanilla", "unit": "can", "perishable": False, "subcategory": "Decorations", "average_price": 1.99, "quantity": 16},
                {"name": "Betty Crocker Pancake Mix Complete", "unit": "box", "perishable": False, "subcategory": "Baking Mixes", "average_price": 2.79, "quantity": 32},
                {"name": "Betty Crocker Decorating Icing", "unit": "tube", "perishable": False, "subcategory": "Decorations", "average_price": 2.99, "quantity": 4.25}
            ],
            "King Arthur": [
                {"name": "King Arthur All-Purpose Flour", "unit": "lb", "perishable": False, "subcategory": "Flour", "average_price": 4.99, "quantity": 5},
                {"name": "King Arthur Bread Flour", "unit": "lb", "perishable": False, "subcategory": "Flour", "average_price": 5.49, "quantity": 5},
                {"name": "King Arthur Whole Wheat Flour", "unit": "lb", "perishable": False, "subcategory": "Flour", "average_price": 5.29, "quantity": 5},
                {"name": "King Arthur Gluten-Free Flour", "unit": "lb", "perishable": False, "subcategory": "Flour", "average_price": 8.99, "quantity": 3},
                {"name": "King Arthur Cake Flour", "unit": "lb", "perishable": False, "subcategory": "Flour", "average_price": 5.99, "quantity": 5},
                {"name": "King Arthur Pastry Flour", "unit": "lb", "perishable": False, "subcategory": "Flour", "average_price": 5.79, "quantity": 5},
                {"name": "King Arthur Pizza Flour Blend", "unit": "lb", "perishable": False, "subcategory": "Flour", "average_price": 6.49, "quantity": 3},
                {"name": "King Arthur Self-Rising Flour", "unit": "lb", "perishable": False, "subcategory": "Flour", "average_price": 5.29, "quantity": 5}
            ],
            "Domino": [
                {"name": "Domino Pure Cane Granulated Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar", "average_price": 2.99, "quantity": 4},
                {"name": "Domino Light Brown Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar", "average_price": 2.49, "quantity": 1},
                {"name": "Domino Dark Brown Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar", "average_price": 2.49, "quantity": 1},
                {"name": "Domino Powdered Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar", "average_price": 2.29, "quantity": 2},
                {"name": "Domino Organic Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar", "average_price": 4.99, "quantity": 4},
                {"name": "Domino Demerara Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar", "average_price": 3.99, "quantity": 1},
                {"name": "Domino Sugar Cubes", "unit": "box", "perishable": False, "subcategory": "Sugar", "average_price": 3.49, "quantity": 126},
                {"name": "Domino Sugar Free Sweetener", "unit": "pack", "perishable": False, "subcategory": "Sugar", "average_price": 4.99, "quantity": 100}
            ],
            "McCormick": [
                {"name": "McCormick Pure Vanilla Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts", "average_price": 6.99, "quantity": 2},
                {"name": "McCormick Ground Cinnamon", "unit": "oz", "perishable": False, "subcategory": "Spices", "average_price": 3.49, "quantity": 2.37},
                {"name": "McCormick Ground Nutmeg", "unit": "oz", "perishable": False, "subcategory": "Spices", "average_price": 4.99, "quantity": 1.12},
                {"name": "McCormick Almond Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts", "average_price": 4.99, "quantity": 1},
                {"name": "McCormick Pumpkin Pie Spice", "unit": "oz", "perishable": False, "subcategory": "Spices", "average_price": 3.99, "quantity": 1.12},
                {"name": "McCormick Food Coloring", "unit": "pack", "perishable": False, "subcategory": "Decorations", "average_price": 3.49, "quantity": 4},
                {"name": "McCormick Pure Lemon Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts", "average_price": 4.99, "quantity": 2},
                {"name": "McCormick Ground Ginger", "unit": "oz", "perishable": False, "subcategory": "Spices", "average_price": 4.49, "quantity": 1.5}
            ],
            "Ghirardelli": [
                {"name": "Ghirardelli Semi-Sweet Chocolate Chips", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 4.99, "quantity": 12},
                {"name": "Ghirardelli Baking Cocoa Powder", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 5.99, "quantity": 8},
                {"name": "Ghirardelli White Chocolate Chips", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 5.49, "quantity": 11},
                {"name": "Ghirardelli Dark Chocolate Melting Wafers", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 6.99, "quantity": 10},
                {"name": "Ghirardelli Milk Chocolate Chips", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 4.99, "quantity": 11.5},
                {"name": "Ghirardelli Bittersweet Chocolate Chips", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 5.49, "quantity": 10},
                {"name": "Ghirardelli Caramel Chips", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 4.99, "quantity": 10},
                {"name": "Ghirardelli Ground Chocolate", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 6.49, "quantity": 8}
            ],
            "Nestle Toll House": [
                {"name": "Nestle Toll House Semi-Sweet Morsels", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 3.99, "quantity": 12},
                {"name": "Nestle Toll House Dark Chocolate Morsels", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 4.29, "quantity": 10},
                {"name": "Nestle Toll House White Morsels", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 4.49, "quantity": 12},
                {"name": "Nestle Toll House Butterscotch Morsels", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 3.99, "quantity": 11},
                {"name": "Nestle Toll House Cocoa Powder", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 4.99, "quantity": 8},
                {"name": "Nestle Toll House Premier White Morsels", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 4.79, "quantity": 12},
                {"name": "Nestle Toll House Milk Chocolate Morsels", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 4.29, "quantity": 11.5},
                {"name": "Nestle Toll House Peanut Butter Chips", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 3.99, "quantity": 10}
            ],
            "Bob's Red Mill": [
                {"name": "Bob's Red Mill Organic All Purpose Flour", "unit": "lb", "perishable": False, "subcategory": "Flour", "average_price": 5.99, "quantity": 5},
                {"name": "Bob's Red Mill Almond Flour", "unit": "lb", "perishable": False, "subcategory": "Flour", "average_price": 12.99, "quantity": 3},
                {"name": "Bob's Red Mill Coconut Flour", "unit": "lb", "perishable": False, "subcategory": "Flour", "average_price": 6.99, "quantity": 1},
                {"name": "Bob's Red Mill Baking Soda", "unit": "oz", "perishable": False, "subcategory": "Baking Mixes", "average_price": 2.99, "quantity": 16},
                {"name": "Bob's Red Mill Baking Powder", "unit": "oz", "perishable": False, "subcategory": "Baking Mixes", "average_price": 4.99, "quantity": 14},
                {"name": "Bob's Red Mill Xanthan Gum", "unit": "oz", "perishable": False, "subcategory": "Baking Mixes", "average_price": 11.99, "quantity": 8},
                {"name": "Bob's Red Mill Vital Wheat Gluten", "unit": "oz", "perishable": False, "subcategory": "Baking Mixes", "average_price": 6.99, "quantity": 22},
                {"name": "Bob's Red Mill Cornstarch", "unit": "lb", "perishable": False, "subcategory": "Baking Mixes", "average_price": 3.99, "quantity": 1}
            ],
            "Wilton": [
                {"name": "Wilton Vanilla Buttercream Frosting", "unit": "can", "perishable": False, "subcategory": "Decorations", "average_price": 3.99, "quantity": 16},
                {"name": "Wilton Sprinkles Assortment", "unit": "pack", "perishable": False, "subcategory": "Decorations", "average_price": 4.99, "quantity": 6},
                {"name": "Wilton Gel Food Coloring", "unit": "pack", "perishable": False, "subcategory": "Decorations", "average_price": 7.99, "quantity": 8},
                {"name": "Wilton Candy Melts", "unit": "pack", "perishable": False, "subcategory": "Baking Chocolate", "average_price": 3.99, "quantity": 12},
                {"name": "Wilton Meringue Powder", "unit": "oz", "perishable": False, "subcategory": "Baking Mixes", "average_price": 5.99, "quantity": 4},
                {"name": "Wilton Decorating Tips Set", "unit": "pack", "perishable": False, "subcategory": "Decorations", "average_price": 9.99, "quantity": 12},
                {"name": "Wilton Fondant", "unit": "pack", "perishable": False, "subcategory": "Decorations", "average_price": 7.99, "quantity": 24},
                {"name": "Wilton Cake Decorating Kit", "unit": "pack", "perishable": False, "subcategory": "Decorations", "average_price": 19.99, "quantity": 1}
            ],
            "C&H": [
                {"name": "C&H Pure Cane Granulated Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar", "average_price": 3.49, "quantity": 4},
                {"name": "C&H Pure Cane Brown Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar", "average_price": 2.99, "quantity": 2},
                {"name": "C&H Powdered Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar", "average_price": 2.79, "quantity": 2},
                {"name": "C&H Organic Raw Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar", "average_price": 4.99, "quantity": 2},
                {"name": "C&H Golden Brown Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar", "average_price": 2.99, "quantity": 2},
                {"name": "C&H Baker's Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar", "average_price": 3.99, "quantity": 4},
                {"name": "C&H Superfine Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar", "average_price": 3.79, "quantity": 1},
                {"name": "C&H Pure Cane Dark Brown Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar", "average_price": 2.99, "quantity": 2}
            ],
            "Nielsen-Massey": [
                {"name": "Nielsen-Massey Madagascar Bourbon Pure Vanilla Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts", "average_price": 19.99, "quantity": 4},
                {"name": "Nielsen-Massey Pure Almond Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts", "average_price": 11.99, "quantity": 2},
                {"name": "Nielsen-Massey Pure Peppermint Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts", "average_price": 9.99, "quantity": 2},
                {"name": "Nielsen-Massey Pure Chocolate Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts", "average_price": 12.99, "quantity": 2},
                {"name": "Nielsen-Massey Pure Coffee Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts", "average_price": 11.99, "quantity": 2},
                {"name": "Nielsen-Massey Pure Orange Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts", "average_price": 10.99, "quantity": 2},
                {"name": "Nielsen-Massey Pure Lemon Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts", "average_price": 10.99, "quantity": 2},
                {"name": "Nielsen-Massey Vanilla Bean Paste", "unit": "oz", "perishable": False, "subcategory": "Extracts", "average_price": 29.99, "quantity": 4}
            ],
            "Diamond": [
                {"name": "Diamond Chopped Walnuts", "unit": "oz", "perishable": False, "subcategory": "Nuts & Seeds", "average_price": 5.99, "quantity": 8},
                {"name": "Diamond Sliced Almonds", "unit": "oz", "perishable": False, "subcategory": "Nuts & Seeds", "average_price": 4.99, "quantity": 6},
                {"name": "Diamond Pecan Halves", "unit": "oz", "perishable": False, "subcategory": "Nuts & Seeds", "average_price": 7.99, "quantity": 8},
                {"name": "Diamond Ground Almond Flour", "unit": "lb", "perishable": False, "subcategory": "Flour", "average_price": 9.99, "quantity": 1},
                {"name": "Diamond Chopped Pecans", "unit": "oz", "perishable": False, "subcategory": "Nuts & Seeds", "average_price": 6.99, "quantity": 8},
                {"name": "Diamond Slivered Almonds", "unit": "oz", "perishable": False, "subcategory": "Nuts & Seeds", "average_price": 5.49, "quantity": 6},
                {"name": "Diamond Pine Nuts", "unit": "oz", "perishable": False, "subcategory": "Nuts & Seeds", "average_price": 9.99, "quantity": 4},
                {"name": "Diamond Macadamia Nuts", "unit": "oz", "perishable": False, "subcategory": "Nuts & Seeds", "average_price": 8.99, "quantity": 6}
            ]
        }
    },
    "Baby Products": {
        "subcategories": ["Diapers", "Baby Food", "Baby Wipes", "Baby Formula", "Baby Care", "Baby Gear", "Baby Bath", "Baby Health"],
        "products": {
            "Pampers": [
                {"name": "Pampers Swaddlers Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 24.99, "quantity": 84},
                {"name": "Pampers Baby Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes", "average_price": 14.99, "quantity": 336},
                {"name": "Pampers Cruisers Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 24.99, "quantity": 80},
                {"name": "Pampers Baby Dry Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 22.99, "quantity": 92},
                {"name": "Pampers Pure Protection Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 29.99, "quantity": 66},
                {"name": "Pampers Aqua Pure Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes", "average_price": 19.99, "quantity": 448},
                {"name": "Pampers Easy Ups Training Pants", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 24.99, "quantity": 60},
                {"name": "Pampers Overnight Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 26.99, "quantity": 48}
            ],
            "Huggies": [
                {"name": "Huggies Little Snugglers Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 24.99, "quantity": 84},
                {"name": "Huggies Natural Care Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes", "average_price": 14.99, "quantity": 336},
                {"name": "Huggies Little Movers Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 24.99, "quantity": 80},
                {"name": "Huggies Special Delivery Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 29.99, "quantity": 66},
                {"name": "Huggies Pull-Ups Training Pants", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 24.99, "quantity": 60},
                {"name": "Huggies Overnight Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 26.99, "quantity": 48},
                {"name": "Huggies One & Done Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes", "average_price": 16.99, "quantity": 448},
                {"name": "Huggies Simply Clean Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes", "average_price": 15.99, "quantity": 576}
            ],
            "Gerber": [
                {"name": "Gerber Organic Baby Food", "unit": "jar", "perishable": True, "subcategory": "Baby Food", "average_price": 1.29, "quantity": 12},
                {"name": "Gerber Puffs Cereal Snack", "unit": "pack", "perishable": False, "subcategory": "Baby Food", "average_price": 2.99, "quantity": 6},
                {"name": "Gerber Graduates Meals", "unit": "pack", "perishable": True, "subcategory": "Baby Food", "average_price": 2.49, "quantity": 8},
                {"name": "Gerber Baby Cereal", "unit": "box", "perishable": False, "subcategory": "Baby Food", "average_price": 3.99, "quantity": 8},
                {"name": "Gerber Fruit & Veggie Melts", "unit": "pack", "perishable": False, "subcategory": "Baby Food", "average_price": 3.49, "quantity": 7},
                {"name": "Gerber Lil' Mixers", "unit": "pack", "perishable": True, "subcategory": "Baby Food", "average_price": 2.79, "quantity": 6},
                {"name": "Gerber Teething Biscuits", "unit": "pack", "perishable": False, "subcategory": "Baby Food", "average_price": 3.29, "quantity": 12},
                {"name": "Gerber Yogurt Melts", "unit": "pack", "perishable": False, "subcategory": "Baby Food", "average_price": 3.99, "quantity": 8}
            ],
            "Similac": [
                {"name": "Similac Advance Infant Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 29.99, "quantity": 6},
                {"name": "Similac Sensitive Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 31.99, "quantity": 6},
                {"name": "Similac Pro-Advance Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 34.99, "quantity": 6},
                {"name": "Similac Pro-Sensitive Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 35.99, "quantity": 6},
                {"name": "Similac Alimentum Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 39.99, "quantity": 4},
                {"name": "Similac NeoSure Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 37.99, "quantity": 4},
                {"name": "Similac For Supplementation", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 32.99, "quantity": 6},
                {"name": "Similac Total Comfort Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 33.99, "quantity": 6}
            ],
            "Enfamil": [
                {"name": "Enfamil NeuroPro Infant Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 34.99, "quantity": 6},
                {"name": "Enfamil Gentlease Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 32.99, "quantity": 6},
                {"name": "Enfamil A.R. Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 33.99, "quantity": 6},
                {"name": "Enfamil Enspire Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 39.99, "quantity": 4},
                {"name": "Enfamil Premium Infant Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 29.99, "quantity": 6},
                {"name": "Enfamil ProSobee Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 31.99, "quantity": 6},
                {"name": "Enfamil Nutramigen Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 41.99, "quantity": 4},
                {"name": "Enfamil Reguline Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 35.99, "quantity": 6}
            ],
            "Johnson's Baby": [
                {"name": "Johnson's Baby Shampoo", "unit": "bottle", "perishable": False, "subcategory": "Baby Bath", "average_price": 5.99, "quantity": 12},
                {"name": "Johnson's Baby Lotion", "unit": "bottle", "perishable": False, "subcategory": "Baby Care", "average_price": 6.99, "quantity": 12},
                {"name": "Johnson's Baby Powder", "unit": "bottle", "perishable": False, "subcategory": "Baby Care", "average_price": 4.99, "quantity": 12},
                {"name": "Johnson's Baby Oil", "unit": "bottle", "perishable": False, "subcategory": "Baby Care", "average_price": 5.49, "quantity": 12},
                {"name": "Johnson's Baby Wash", "unit": "bottle", "perishable": False, "subcategory": "Baby Bath", "average_price": 6.49, "quantity": 12},
                {"name": "Johnson's Baby Diaper Rash Cream", "unit": "tube", "perishable": False, "subcategory": "Baby Care", "average_price": 7.99, "quantity": 12},
                {"name": "Johnson's Baby Bubble Bath", "unit": "bottle", "perishable": False, "subcategory": "Baby Bath", "average_price": 5.99, "quantity": 12},
                {"name": "Johnson's Baby Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes", "average_price": 3.99, "quantity": 24}
            ]
        }
    },
    "Baby Products": {
        "subcategories": ["Diapers", "Baby Food", "Baby Wipes", "Baby Formula", "Baby Care", "Baby Gear", "Baby Bath", "Baby Health"],
        "products": {
            "Pampers": [
                {"name": "Pampers Swaddlers Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 39.99, "quantity": 120},
                {"name": "Pampers Baby Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes", "average_price": 14.99, "quantity": 504},
                {"name": "Pampers Cruisers Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 37.99, "quantity": 100},
                {"name": "Pampers Baby Dry Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 35.99, "quantity": 112},
                {"name": "Pampers Pure Protection Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 41.99, "quantity": 88},
                {"name": "Pampers Aqua Pure Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes", "average_price": 16.99, "quantity": 448},
                {"name": "Pampers Easy Ups Training Pants", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 24.99, "quantity": 66},
                {"name": "Pampers Overnight Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 26.99, "quantity": 48}
            ],
            "Huggies": [
                {"name": "Huggies Little Snugglers Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 38.99, "quantity": 116},
                {"name": "Huggies Natural Care Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes", "average_price": 14.99, "quantity": 552},
                {"name": "Huggies Little Movers Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 37.99, "quantity": 104},
                {"name": "Huggies Special Delivery Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 42.99, "quantity": 88},
                {"name": "Huggies Pull-Ups Training Pants", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 25.99, "quantity": 74},
                {"name": "Huggies Overnight Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers", "average_price": 27.99, "quantity": 52},
                {"name": "Huggies One & Done Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes", "average_price": 15.99, "quantity": 504},
                {"name": "Huggies Simply Clean Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes", "average_price": 13.99, "quantity": 576}
            ],
            "Gerber": [
                {"name": "Gerber Organic Baby Food", "unit": "jar", "perishable": True, "subcategory": "Baby Food", "average_price": 1.29, "quantity": 12},
                {"name": "Gerber Puffs Cereal Snack", "unit": "pack", "perishable": False, "subcategory": "Baby Food", "average_price": 2.99, "quantity": 6},
                {"name": "Gerber Graduates Meals", "unit": "pack", "perishable": True, "subcategory": "Baby Food", "average_price": 2.49, "quantity": 8},
                {"name": "Gerber Baby Cereal", "unit": "box", "perishable": False, "subcategory": "Baby Food", "average_price": 3.99, "quantity": 8},
                {"name": "Gerber Fruit & Veggie Melts", "unit": "pack", "perishable": False, "subcategory": "Baby Food", "average_price": 3.49, "quantity": 7},
                {"name": "Gerber Lil' Mixers", "unit": "pack", "perishable": True, "subcategory": "Baby Food", "average_price": 2.79, "quantity": 6},
                {"name": "Gerber Teething Biscuits", "unit": "pack", "perishable": False, "subcategory": "Baby Food", "average_price": 3.29, "quantity": 12},
                {"name": "Gerber Yogurt Melts", "unit": "pack", "perishable": False, "subcategory": "Baby Food", "average_price": 3.99, "quantity": 8}
            ],
            "Similac": [
                {"name": "Similac Advance Infant Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 29.99, "quantity": 6},
                {"name": "Similac Sensitive Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 31.99, "quantity": 6},
                {"name": "Similac Pro-Advance Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 34.99, "quantity": 6},
                {"name": "Similac Pro-Sensitive Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 35.99, "quantity": 6},
                {"name": "Similac Alimentum Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 39.99, "quantity": 4},
                {"name": "Similac NeoSure Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 37.99, "quantity": 4},
                {"name": "Similac For Supplementation", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 32.99, "quantity": 6},
                {"name": "Similac Total Comfort Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 33.99, "quantity": 6}
            ],
            "Enfamil": [
                {"name": "Enfamil NeuroPro Infant Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 34.99, "quantity": 6},
                {"name": "Enfamil Gentlease Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 32.99, "quantity": 6},
                {"name": "Enfamil A.R. Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 33.99, "quantity": 6},
                {"name": "Enfamil Enspire Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 39.99, "quantity": 4},
                {"name": "Enfamil Premium Infant Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 29.99, "quantity": 6},
                {"name": "Enfamil ProSobee Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 31.99, "quantity": 6},
                {"name": "Enfamil Nutramigen Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 41.99, "quantity": 4},
                {"name": "Enfamil Reguline Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 35.99, "quantity": 6}
            ],
            "Johnson's Baby": [
                {"name": "Johnson's Baby Shampoo", "unit": "bottle", "perishable": False, "subcategory": "Baby Bath", "average_price": 5.99, "quantity": 12},
                {"name": "Johnson's Baby Lotion", "unit": "bottle", "perishable": False, "subcategory": "Baby Care", "average_price": 6.99, "quantity": 12},
                {"name": "Johnson's Baby Powder", "unit": "bottle", "perishable": False, "subcategory": "Baby Care", "average_price": 4.99, "quantity": 12},
                {"name": "Johnson's Baby Oil", "unit": "bottle", "perishable": False, "subcategory": "Baby Care", "average_price": 5.49, "quantity": 12},
                {"name": "Johnson's Baby Wash", "unit": "bottle", "perishable": False, "subcategory": "Baby Bath", "average_price": 6.49, "quantity": 12},
                {"name": "Johnson's Baby Bubble Bath", "unit": "bottle", "perishable": False, "subcategory": "Baby Bath", "average_price": 5.99, "quantity": 12},
                {"name": "Johnson's Baby Moisturizing Cream", "unit": "jar", "perishable": False, "subcategory": "Baby Care", "average_price": 7.49, "quantity": 12},
                {"name": "Johnson's Baby Diaper Rash Cream", "unit": "tube", "perishable": False, "subcategory": "Baby Care", "average_price": 7.99, "quantity": 12}
            ],
            "Earth's Best": [
                {"name": "Earth's Best Organic Baby Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula", "average_price": 32.99, "quantity": 6},
                {"name": "Earth's Best Organic Baby Food", "unit": "jar", "perishable": True, "subcategory": "Baby Food", "average_price": 1.49, "quantity": 12},
                {"name": "Earth's Best Organic Infant Cereal", "unit": "box", "perishable": False, "subcategory": "Baby Food", "average_price": 4.49, "quantity": 8},
                {"name": "Earth's Best Organic Snacks", "unit": "pack", "perishable": False, "subcategory": "Baby Food", "average_price": 3.99, "quantity": 6},
                {"name": "Earth's Best Organic Baby Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes", "average_price": 4.99, "quantity": 64},
                {"name": "Earth's Best Organic Teething Biscuits", "unit": "pack", "perishable": False, "subcategory": "Baby Food", "average_price": 3.79, "quantity": 12},
                {"name": "Earth's Best Organic Toddler Snacks", "unit": "pack", "perishable": False, "subcategory": "Baby Food", "average_price": 4.29, "quantity": 6},
                {"name": "Earth's Best Organic Baby Care", "unit": "bottle", "perishable": False, "subcategory": "Baby Care", "average_price": 7.99, "quantity": 8}
            ],
            "Plum Organics": [
                {"name": "Plum Organics Baby Food Pouches", "unit": "pouch", "perishable": True, "subcategory": "Baby Food", "average_price": 1.79, "quantity": 12},
                {"name": "Plum Organics Teething Crackers", "unit": "pack", "perishable": False, "subcategory": "Baby Food", "average_price": 3.49, "quantity": 6},
                {"name": "Plum Organics Tot Snacks", "unit": "pack", "perishable": False, "subcategory": "Baby Food", "average_price": 3.99, "quantity": 6},
                {"name": "Plum Organics Mighty Snack Bars", "unit": "pack", "perishable": False, "subcategory": "Baby Food", "average_price": 4.29, "quantity": 5},
                {"name": "Plum Organics Super Puffs", "unit": "pack", "perishable": False, "subcategory": "Baby Food", "average_price": 3.79, "quantity": 6},
                {"name": "Plum Organics Mighty Morning Bars", "unit": "pack", "perishable": False, "subcategory": "Baby Food", "average_price": 4.49, "quantity": 5},
                {"name": "Plum Organics Mighty Veggie Blends", "unit": "pouch", "perishable": True, "subcategory": "Baby Food", "average_price": 1.99, "quantity": 12},
                {"name": "Plum Organics Mighty Protein & Fiber", "unit": "pouch", "perishable": True, "subcategory": "Baby Food", "average_price": 2.29, "quantity": 12}
            ]
        }
    },
    "Beverages": {
        "subcategories": ["Soda", "Juice", "Water", "Coffee", "Tea", "Energy Drinks", "Sports Drinks"],
        "products": {
            "Coca-Cola": [
                {"name": "Coca-Cola Classic", "unit": "can", "perishable": False, "subcategory": "Soda", "average_price": 0.75, "quantity": 12},
                {"name": "Diet Coke", "unit": "can", "perishable": False, "subcategory": "Soda", "average_price": 0.75, "quantity": 12},
                {"name": "Coca-Cola Zero Sugar", "unit": "can", "perishable": False, "subcategory": "Soda", "average_price": 0.75, "quantity": 12},
                {"name": "Sprite", "unit": "can", "perishable": False, "subcategory": "Soda", "average_price": 0.75, "quantity": 12},
                {"name": "Fanta Orange", "unit": "can", "perishable": False, "subcategory": "Soda", "average_price": 0.75, "quantity": 12}
            ],
            "Pepsi": [
                {"name": "Pepsi", "unit": "can", "perishable": False, "subcategory": "Soda", "average_price": 0.75, "quantity": 12},
                {"name": "Diet Pepsi", "unit": "can", "perishable": False, "subcategory": "Soda", "average_price": 0.75, "quantity": 12},
                {"name": "Pepsi Max", "unit": "can", "perishable": False, "subcategory": "Soda", "average_price": 0.75, "quantity": 12},
                {"name": "Mountain Dew", "unit": "can", "perishable": False, "subcategory": "Soda", "average_price": 0.75, "quantity": 12},
                {"name": "Sierra Mist", "unit": "can", "perishable": False, "subcategory": "Soda", "average_price": 0.75, "quantity": 12}
            ],
            "Nestle": [
                {"name": "Nestle Pure Life Water", "unit": "bottle", "perishable": False, "subcategory": "Water", "average_price": 0.99, "quantity": 24},
                {"name": "Nestle Milo", "unit": "can", "perishable": False, "subcategory": "Coffee", "average_price": 3.99, "quantity": 6},
                {"name": "Nestle Coffee-Mate Creamer", "unit": "bottle", "perishable": True, "subcategory": "Coffee", "average_price": 3.49, "quantity": 8}
            ],
            "Tropicana": [
                {"name": "Tropicana Orange Juice", "unit": "bottle", "perishable": True, "subcategory": "Juice", "average_price": 3.99, "quantity": 6},
                {"name": "Tropicana Apple Juice", "unit": "bottle", "perishable": True, "subcategory": "Juice", "average_price": 3.49, "quantity": 6},
                {"name": "Tropicana Lemonade", "unit": "bottle", "perishable": True, "subcategory": "Juice", "average_price": 2.99, "quantity": 6}
            ],
            "Lipton": [
                {"name": "Lipton Iced Tea Lemon", "unit": "bottle", "perishable": False, "subcategory": "Tea", "average_price": 1.99, "quantity": 12},
                {"name": "Lipton Green Tea Citrus", "unit": "bottle", "perishable": False, "subcategory": "Tea", "average_price": 1.99, "quantity": 12},
                {"name": "Lipton Brisk Iced Tea", "unit": "can", "perishable": False, "subcategory": "Tea", "average_price": 0.99, "quantity": 12}
            ],
            "Red Bull": [
                {"name": "Red Bull Energy Drink", "unit": "can", "perishable": False, "subcategory": "Energy Drinks", "average_price": 2.49, "quantity": 24},
                {"name": "Red Bull Sugarfree", "unit": "can", "perishable": False, "subcategory": "Energy Drinks", "average_price": 2.49, "quantity": 24},
                {"name": "Red Bull Tropical Edition", "unit": "can", "perishable": False, "subcategory": "Energy Drinks", "average_price": 2.49, "quantity": 24}
            ],
            "Gatorade": [
                {"name": "Gatorade Thirst Quencher Lemon-Lime", "unit": "bottle", "perishable": False, "subcategory": "Sports Drinks", "average_price": 1.49, "quantity": 12},
                {"name": "Gatorade Zero Glacier Freeze", "unit": "bottle", "perishable": False, "subcategory": "Sports Drinks", "average_price": 1.49, "quantity": 12},
                {"name": "Gatorade Protein Shake", "unit": "bottle", "perishable": True, "subcategory": "Sports Drinks", "average_price": 2.99, "quantity": 6}
            ],
            "Starbucks": [
                {"name": "Starbucks Frappuccino", "unit": "bottle", "perishable": True, "subcategory": "Coffee", "average_price": 2.99, "quantity": 6},
                {"name": "Starbucks Doubleshot Espresso", "unit": "can", "perishable": True, "subcategory": "Coffee", "average_price": 2.49, "quantity": 12},
                {"name": "Starbucks Cold Brew", "unit": "bottle", "perishable": True, "subcategory": "Coffee", "average_price": 3.49, "quantity": 6}
            ],
            "Arizona": [
                {"name": "Arizona Green Tea", "unit": "can", "perishable": False, "subcategory": "Tea", "average_price": 0.99, "quantity": 24},
                {"name": "Arizona Arnold Palmer", "unit": "can", "perishable": False, "subcategory": "Tea", "average_price": 0.99, "quantity": 24},
                {"name": "Arizona Mucho Mango", "unit": "can", "perishable": False, "subcategory": "Juice", "average_price": 0.99, "quantity": 24}
            ],
            "Dr Pepper": [
                {"name": "Dr Pepper Original", "unit": "can", "perishable": False, "subcategory": "Soda", "average_price": 0.75, "quantity": 12},
                {"name": "Dr Pepper Cherry", "unit": "can", "perishable": False, "subcategory": "Soda", "average_price": 0.75, "quantity": 12},
                {"name": "Dr Pepper & Cream Soda", "unit": "can", "perishable": False, "subcategory": "Soda", "average_price": 0.75, "quantity": 12}
            ],
            "Monster": [
                {"name": "Monster Energy Original", "unit": "can", "perishable": False, "subcategory": "Energy Drinks", "average_price": 2.49, "quantity": 24},
                {"name": "Monster Ultra Paradise", "unit": "can", "perishable": False, "subcategory": "Energy Drinks", "average_price": 2.49, "quantity": 24},
                {"name": "Monster Mango Loco", "unit": "can", "perishable": False, "subcategory": "Energy Drinks", "average_price": 2.49, "quantity": 24}
            ],
            "Aquafina": [
                {"name": "Aquafina Purified Water", "unit": "bottle", "perishable": False, "subcategory": "Water", "average_price": 0.99, "quantity": 24},
                {"name": "Aquafina FlavorSplash Grape", "unit": "bottle", "perishable": False, "subcategory": "Water", "average_price": 1.29, "quantity": 12},
                {"name": "Aquafina Sparkling Black Cherry", "unit": "can", "perishable": False, "subcategory": "Water", "average_price": 0.99, "quantity": 12}
            ],
            "Minute Maid": [
                {"name": "Minute Maid Lemonade", "unit": "bottle", "perishable": True, "subcategory": "Juice", "average_price": 1.99, "quantity": 12},
                {"name": "Minute Maid Fruit Punch", "unit": "bottle", "perishable": True, "subcategory": "Juice", "average_price": 1.99, "quantity": 12},
                {"name": "Minute Maid Apple Juice", "unit": "bottle", "perishable": True, "subcategory": "Juice", "average_price": 1.99, "quantity": 12}
            ],
            "Snapple": [
                {"name": "Snapple Peach Tea", "unit": "bottle", "perishable": False, "subcategory": "Tea", "average_price": 1.79, "quantity": 12},
                {"name": "Snapple Lemon Tea", "unit": "bottle", "perishable": False, "subcategory": "Tea", "average_price": 1.79, "quantity": 12},
                {"name": "Snapple Kiwi Strawberry", "unit": "bottle", "perishable": False, "subcategory": "Juice", "average_price": 1.79, "quantity": 12}
            ],
            "V8": [
                {"name": "V8 Original Vegetable Juice", "unit": "bottle", "perishable": True, "subcategory": "Juice", "average_price": 2.99, "quantity": 6},
                {"name": "V8 Splash Tropical Blend", "unit": "bottle", "perishable": True, "subcategory": "Juice", "average_price": 2.49, "quantity": 6},
                {"name": "V8 Energy Pomegranate Blueberry", "unit": "can", "perishable": False, "subcategory": "Energy Drinks", "average_price": 1.99, "quantity": 12}
            ]
        }
    },
    "Bakery": {
        "subcategories": ["Bread", "Pastries", "Cakes", "Cookies", "Bagels"],
        "products": {
            "Wonder": [
                {"name": "Wonder Classic White Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 2.99, "quantity": 20},
                {"name": "Wonder Whole Wheat Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 3.49, "quantity": 20},
                {"name": "Wonder Classic Hamburger Buns", "unit": "pack", "perishable": True, "subcategory": "Bread", "average_price": 2.79, "quantity": 12}
            ],
            "Sara Lee": [
                {"name": "Sara Lee Classic Cheesecake", "unit": "piece", "perishable": True, "subcategory": "Cakes", "average_price": 12.99, "quantity": 8},
                {"name": "Sara Lee Pound Cake", "unit": "piece", "perishable": True, "subcategory": "Cakes", "average_price": 5.99, "quantity": 12},
                {"name": "Sara Lee Butter Streusel Coffee Cake", "unit": "piece", "perishable": True, "subcategory": "Cakes", "average_price": 6.99, "quantity": 10}
            ],
            "Pepperidge Farm": [
                {"name": "Pepperidge Farm Milano Cookies", "unit": "pack", "perishable": False, "subcategory": "Cookies", "average_price": 3.99, "quantity": 24},
                {"name": "Pepperidge Farm Goldfish Crackers", "unit": "pack", "perishable": False, "subcategory": "Cookies", "average_price": 2.49, "quantity": 36},
                {"name": "Pepperidge Farm Cinnamon Swirl Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 3.99, "quantity": 18}
            ],
            "Entenmann's": [
                {"name": "Entenmann's Rich Frosted Donuts", "unit": "pack", "perishable": True, "subcategory": "Pastries", "average_price": 4.99, "quantity": 12},
                {"name": "Entenmann's Little Bites Muffins", "unit": "pack", "perishable": True, "subcategory": "Pastries", "average_price": 3.99, "quantity": 24},
                {"name": "Entenmann's Crumb Cake", "unit": "pack", "perishable": True, "subcategory": "Cakes", "average_price": 5.99, "quantity": 12}
            ],
            "Hostess": [
                {"name": "Hostess Twinkies", "unit": "pack", "perishable": True, "subcategory": "Pastries", "average_price": 3.99, "quantity": 24},
                {"name": "Hostess CupCakes", "unit": "pack", "perishable": True, "subcategory": "Pastries", "average_price": 3.99, "quantity": 24},
                {"name": "Hostess Donettes", "unit": "pack", "perishable": True, "subcategory": "Pastries", "average_price": 3.49, "quantity": 24}
            ],
            "Thomas'": [
                {"name": "Thomas' English Muffins", "unit": "pack", "perishable": True, "subcategory": "Bread", "average_price": 3.99, "quantity": 18},
                {"name": "Thomas' Bagels", "unit": "pack", "perishable": True, "subcategory": "Bagels", "average_price": 4.49, "quantity": 16},
                {"name": "Thomas' Swirl Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 3.99, "quantity": 18}
            ],
            "King's Hawaiian": [
                {"name": "King's Hawaiian Sweet Rolls", "unit": "pack", "perishable": True, "subcategory": "Bread", "average_price": 3.99, "quantity": 24},
                {"name": "King's Hawaiian Mini Sub Rolls", "unit": "pack", "perishable": True, "subcategory": "Bread", "average_price": 3.99, "quantity": 24},
                {"name": "King's Hawaiian Round Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 4.99, "quantity": 16}
            ],
            "Arnold": [
                {"name": "Arnold Whole Grains Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 3.99, "quantity": 20},
                {"name": "Arnold Sandwich Thins", "unit": "pack", "perishable": True, "subcategory": "Bread", "average_price": 3.49, "quantity": 24},
                {"name": "Arnold Country White Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 3.49, "quantity": 20}
            ],
            "Nature's Own": [
                {"name": "Nature's Own Honey Wheat Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 3.49, "quantity": 20},
                {"name": "Nature's Own Butterbread", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 3.29, "quantity": 20},
                {"name": "Nature's Own Honey Wheat Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread"},
                {"name": "Nature's Own Butterbread", "unit": "loaf", "perishable": True, "subcategory": "Bread"},
                {"name": "Nature's Own 100% Whole Wheat", "unit": "loaf", "perishable": True, "subcategory": "Bread"}
            ],
            "Dave's Killer Bread": [
                {"name": "Dave's Killer Bread 21 Whole Grains", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 5.99, "quantity": 16},
                {"name": "Dave's Killer Bread Good Seed", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 5.99, "quantity": 16},
                {"name": "Dave's Killer Bread Powerseed", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 5.99, "quantity": 16},
                {"name": "Dave's Killer Bread White Bread Done Right", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 5.99, "quantity": 16},
                {"name": "Dave's Killer Bread Thin-Sliced 21 Whole Grains", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 5.99, "quantity": 16}
            ],
            "La Brea Bakery": [
                {"name": "La Brea Bakery French Baguette", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 3.99, "quantity": 12},
                {"name": "La Brea Bakery Sourdough Loaf", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 4.99, "quantity": 12},
                {"name": "La Brea Bakery Ciabatta Rolls", "unit": "pack", "perishable": True, "subcategory": "Bread", "average_price": 4.49, "quantity": 8},
                {"name": "La Brea Bakery Whole Grain Loaf", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 4.99, "quantity": 12},
                {"name": "La Brea Bakery Rosemary Olive Oil Round", "unit": "loaf", "perishable": True, "subcategory": "Bread", "average_price": 5.49, "quantity": 10}
            ]
        }
    },
    "Breakfast & Cereal": {
        "subcategories": ["Cereal", "Oatmeal", "Pancake Mix", "Granola"],
        "brands": {
            "Kellogg's": [
                {"name": "Kellogg's Corn Flakes", "unit": "box", "perishable": False, "subcategory": "Cereal", "average_price": 3.99, "quantity": 24},
                {"name": "Kellogg's Frosted Flakes", "unit": "box", "perishable": False, "subcategory": "Cereal", "average_price": 4.29, "quantity": 24},
                {"name": "Kellogg's Special K", "unit": "box", "perishable": False, "subcategory": "Cereal", "average_price": 4.49, "quantity": 20}
            ],
            "General Mills": [
                {"name": "Cheerios", "unit": "box", "perishable": False, "subcategory": "Cereal", "average_price": 3.99, "quantity": 24},
                {"name": "Lucky Charms", "unit": "box", "perishable": False, "subcategory": "Cereal", "average_price": 4.49, "quantity": 20},
                {"name": "Cinnamon Toast Crunch", "unit": "box", "perishable": False, "subcategory": "Cereal", "average_price": 4.29, "quantity": 22}
            ],
            "Quaker": [
                {"name": "Quaker Instant Oatmeal", "unit": "box", "perishable": False, "subcategory": "Oatmeal", "average_price": 3.79, "quantity": 30},
                {"name": "Quaker Life Cereal", "unit": "box", "perishable": False, "subcategory": "Cereal", "average_price": 3.99, "quantity": 24},
                {"name": "Quaker Granola Bars", "unit": "box", "perishable": False, "subcategory": "Granola", "average_price": 3.49, "quantity": 36}
            ],
            "Nature Valley": [
                {"name": "Nature Valley Crunchy Granola Bars", "unit": "box", "perishable": False, "subcategory": "Granola", "average_price": 3.99, "quantity": 30},
                {"name": "Nature Valley Sweet & Salty Nut Bars", "unit": "box", "perishable": False, "subcategory": "Granola", "average_price": 4.29, "quantity": 28}
            ],
            "Aunt Jemima": [
                {"name": "Aunt Jemima Pancake Mix", "unit": "box", "perishable": False, "subcategory": "Pancake Mix", "average_price": 3.49, "quantity": 24},
                {"name": "Aunt Jemima Syrup", "unit": "bottle", "perishable": False, "subcategory": "Pancake Mix", "average_price": 3.99, "quantity": 20}
            ]
        }
    },
    "Dairy": {
        "subcategories": ["Milk", "Cheese", "Yogurt", "Butter", "Cream", "Sour Cream", "Cottage Cheese", "Ice Cream"],
        "brands": {
            "Land O'Lakes": [
                {"name": "Land O'Lakes Butter with Canola Oil", "unit": "pack", "perishable": True, "subcategory": "Butter", "average_price": 4.49, "quantity": 24},
                {"name": "Land O'Lakes European Style Butter", "unit": "pack", "perishable": True, "subcategory": "Butter", "average_price": 5.99, "quantity": 20},
                {"name": "Land O'Lakes Half & Half Creamer", "unit": "carton", "perishable": True, "subcategory": "Cream", "average_price": 2.99, "quantity": 30},
                {"name": "Land O'Lakes Heavy Whipping Cream", "unit": "carton", "perishable": True, "subcategory": "Cream", "average_price": 3.49, "quantity": 24},
                {"name": "Land O'Lakes Light Butter Spread", "unit": "tub", "perishable": True, "subcategory": "Butter", "average_price": 3.99, "quantity": 24},
                {"name": "Land O'Lakes Salted Butter Sticks", "unit": "pack", "perishable": True, "subcategory": "Butter", "average_price": 4.99, "quantity": 24}
            ],
            "Kraft": [
                {"name": "Kraft Singles American Cheese Slices", "unit": "pack", "perishable": True, "subcategory": "Cheese", "average_price": 3.99, "quantity": 30},
                {"name": "Kraft Sharp Cheddar Cheese Block", "unit": "block", "perishable": True, "subcategory": "Cheese", "average_price": 4.49, "quantity": 24},
                {"name": "Kraft Shredded Mozzarella Cheese", "unit": "pack", "perishable": True, "subcategory": "Cheese", "average_price": 3.99, "quantity": 28},
                {"name": "Kraft Mexican Style Cheese Blend", "unit": "pack", "perishable": True, "subcategory": "Cheese", "average_price": 4.29, "quantity": 26},
                {"name": "Kraft Philadelphia Cream Cheese", "unit": "pack", "perishable": True, "subcategory": "Cheese", "average_price": 3.49, "quantity": 32},
                {"name": "Kraft Parmesan Grated Cheese", "unit": "bottle", "perishable": True, "subcategory": "Cheese", "average_price": 4.99, "quantity": 20}
            ],
            "Yoplait": [
                {"name": "Yoplait Original Strawberry Yogurt", "unit": "cup", "perishable": True, "subcategory": "Yogurt", "average_price": 0.79, "quantity": 48},
                {"name": "Yoplait Light Vanilla Yogurt", "unit": "cup", "perishable": True, "subcategory": "Yogurt", "average_price": 0.79, "quantity": 48},
                {"name": "Yoplait Greek Blueberry Yogurt", "unit": "cup", "perishable": True, "subcategory": "Yogurt", "average_price": 1.29, "quantity": 36},
                {"name": "Yoplait Whips! Chocolate Mousse", "unit": "cup", "perishable": True, "subcategory": "Yogurt", "average_price": 0.99, "quantity": 40},
                {"name": "Yoplait Go-GURT Portable Yogurt", "unit": "pack", "perishable": True, "subcategory": "Yogurt", "average_price": 3.99, "quantity": 24},
                {"name": "Yoplait Oui French Style Yogurt", "unit": "jar", "perishable": True, "subcategory": "Yogurt", "average_price": 1.49, "quantity": 32}
            ],
            "Chobani": [
                {"name": "Chobani Greek Yogurt Strawberry", "unit": "cup", "perishable": True, "subcategory": "Yogurt", "average_price": 1.49, "quantity": 36},
                {"name": "Chobani Zero Sugar Plain Yogurt", "unit": "cup", "perishable": True, "subcategory": "Yogurt", "average_price": 1.69, "quantity": 32},
                {"name": "Chobani Flip Almond Coco Loco", "unit": "pack", "perishable": True, "subcategory": "Yogurt", "average_price": 1.79, "quantity": 30},
                {"name": "Chobani Complete Vanilla Shake", "unit": "bottle", "perishable": True, "subcategory": "Yogurt", "average_price": 2.49, "quantity": 24},
                {"name": "Chobani Probiotic Drink", "unit": "bottle", "perishable": True, "subcategory": "Yogurt", "average_price": 2.99, "quantity": 20},
                {"name": "Chobani Less Sugar Vanilla & Cinnamon", "unit": "cup", "perishable": True, "subcategory": "Yogurt", "average_price": 1.59, "quantity": 34}
            ],
            "Horizon Organic": [
                {"name": "Horizon Organic Whole Milk", "unit": "carton", "perishable": True, "subcategory": "Milk", "average_price": 4.99, "quantity": 24},
                {"name": "Horizon Organic 2% Milk", "unit": "carton", "perishable": True, "subcategory": "Milk", "average_price": 4.99, "quantity": 24},
                {"name": "Horizon Organic Heavy Cream", "unit": "carton", "perishable": True, "subcategory": "Cream", "average_price": 3.99, "quantity": 20},
                {"name": "Horizon Organic String Cheese", "unit": "pack", "perishable": True, "subcategory": "Cheese", "average_price": 4.49, "quantity": 24},
                {"name": "Horizon Organic Butter", "unit": "pack", "perishable": True, "subcategory": "Butter", "average_price": 5.49, "quantity": 20},
                {"name": "Horizon Organic Chocolate Milk", "unit": "carton", "perishable": True, "subcategory": "Milk", "average_price": 5.29, "quantity": 22}
            ],
            "Tillamook": [
                {"name": "Tillamook Sharp Cheddar Cheese", "unit": "block", "perishable": True, "subcategory": "Cheese", "average_price": 5.99, "quantity": 20},
                {"name": "Tillamook Ice Cream Vanilla Bean", "unit": "tub", "perishable": True, "subcategory": "Ice Cream", "average_price": 5.49, "quantity": 16},
                {"name": "Tillamook Greek Yogurt", "unit": "cup", "perishable": True, "subcategory": "Yogurt", "average_price": 1.79, "quantity": 30},
                {"name": "Tillamook Medium Cheddar Slices", "unit": "pack", "perishable": True, "subcategory": "Cheese", "average_price": 4.99, "quantity": 24},
                {"name": "Tillamook Farmstyle Cream Cheese Spread", "unit": "tub", "perishable": True, "subcategory": "Cheese", "average_price": 3.99, "quantity": 24},
                {"name": "Tillamook Premium Sour Cream", "unit": "tub", "perishable": True, "subcategory": "Sour Cream", "average_price": 3.49, "quantity": 24}
            ],
            "Daisy": [
                {"name": "Daisy Pure & Natural Sour Cream", "unit": "tub", "perishable": True, "subcategory": "Sour Cream", "average_price": 2.99, "quantity": 30},
                {"name": "Daisy Light Sour Cream", "unit": "tub", "perishable": True, "subcategory": "Sour Cream", "average_price": 2.99, "quantity": 28},
                {"name": "Daisy Cottage Cheese 4%", "unit": "tub", "perishable": True, "subcategory": "Cottage Cheese", "average_price": 3.49, "quantity": 24},
                {"name": "Daisy Low Fat Cottage Cheese", "unit": "tub", "perishable": True, "subcategory": "Cottage Cheese", "average_price": 3.49, "quantity": 24},
                {"name": "Daisy Squeeze Sour Cream", "unit": "bottle", "perishable": True, "subcategory": "Sour Cream", "average_price": 3.29, "quantity": 24}
            ],
            "Breyers": [
                {"name": "Breyers Natural Vanilla Ice Cream", "unit": "tub", "perishable": True, "subcategory": "Ice Cream", "average_price": 5.49, "quantity": 16},
                {"name": "Breyers Chocolate Ice Cream", "unit": "tub", "perishable": True, "subcategory": "Ice Cream", "average_price": 5.49, "quantity": 16},
                {"name": "Breyers CarbSmart Vanilla", "unit": "tub", "perishable": True, "subcategory": "Ice Cream", "average_price": 5.99, "quantity": 14},
                {"name": "Breyers Mint Chocolate Chip", "unit": "tub", "perishable": True, "subcategory": "Ice Cream", "average_price": 5.49, "quantity": 16},
                {"name": "Breyers Non-Dairy Oreo", "unit": "tub", "perishable": True, "subcategory": "Ice Cream", "average_price": 5.99, "quantity": 14}
            ],
            "Organic Valley": [
                {"name": "Organic Valley Whole Milk", "unit": "carton", "perishable": True, "subcategory": "Milk", "average_price": 5.99, "quantity": 20},
                {"name": "Organic Valley Grass-fed Butter", "unit": "pack", "perishable": True, "subcategory": "Butter", "average_price": 6.49, "quantity": 18},
                {"name": "Organic Valley String Cheese", "unit": "pack", "perishable": True, "subcategory": "Cheese", "average_price": 5.49, "quantity": 20},
                {"name": "Organic Valley Heavy Whipping Cream", "unit": "carton", "perishable": True, "subcategory": "Cream", "average_price": 4.99, "quantity": 18},
                {"name": "Organic Valley Raw Cheddar Cheese", "unit": "block", "perishable": True, "subcategory": "Cheese", "average_price": 6.99, "quantity": 16}
            ],
            "Sargento": [
                {"name": "Sargento Sharp Cheddar Cheese Sticks", "unit": "pack", "perishable": True, "subcategory": "Cheese", "average_price": 4.49, "quantity": 24},
                {"name": "Sargento Mozzarella String Cheese", "unit": "pack", "perishable": True, "subcategory": "Cheese", "average_price": 4.49, "quantity": 24},
                {"name": "Sargento Balanced Breaks Snacks", "unit": "pack", "perishable": True, "subcategory": "Cheese", "average_price": 3.99, "quantity": 28},
                {"name": "Sargento Shredded 4 Cheese Mexican", "unit": "pack", "perishable": True, "subcategory": "Cheese", "average_price": 3.99, "quantity": 26},
                {"name": "Sargento Ultra Thin Swiss Cheese", "unit": "pack", "perishable": True, "subcategory": "Cheese", "average_price": 4.29, "quantity": 24}
            ],
            "Dannon": [
                {"name": "Dannon Light & Fit Greek Yogurt", "unit": "cup", "perishable": True, "subcategory": "Yogurt", "average_price": 1.29, "quantity": 36},
                {"name": "Dannon Activia Probiotic Yogurt", "unit": "pack", "perishable": True, "subcategory": "Yogurt", "average_price": 4.99, "quantity": 24},
                {"name": "Dannon Oikos Triple Zero", "unit": "cup", "perishable": True, "subcategory": "Yogurt", "average_price": 1.49, "quantity": 32},
                {"name": "Dannon Two Good Greek Yogurt", "unit": "cup", "perishable": True, "subcategory": "Yogurt", "average_price": 1.49, "quantity": 32},
                {"name": "Dannon Light & Fit Cottage Cheese", "unit": "tub", "perishable": True, "subcategory": "Cottage Cheese", "average_price": 3.49, "quantity": 24}
            ],
            "Cabot": [
                {"name": "Cabot Seriously Sharp Cheddar", "unit": "block", "perishable": True, "subcategory": "Cheese", "average_price": 5.99, "quantity": 20},
                {"name": "Cabot Vermont Sharp Cheddar", "unit": "block", "perishable": True, "subcategory": "Cheese", "average_price": 5.49, "quantity": 22},
                {"name": "Cabot Greek Yogurt", "unit": "cup", "perishable": True, "subcategory": "Yogurt", "average_price": 1.79, "quantity": 30},
                {"name": "Cabot Cottage Cheese", "unit": "tub", "perishable": True, "subcategory": "Cottage Cheese", "average_price": 3.99, "quantity": 24},
                {"name": "Cabot Light Sour Cream", "unit": "tub", "perishable": True, "subcategory": "Sour Cream", "average_price": 3.49, "quantity": 24}
            ]
        }
    },
    "Meat": {
        "subcategories": ["Beef", "Chicken", "Pork", "Turkey", "Lamb", "Sausage", "Deli Meats", "Game Meat"],
        "products": {
            "Tyson": [
                {"name": "Tyson Fresh Chicken Wings", "unit": "pack", "perishable": True, "subcategory": "Chicken", "average_price": 8.99, "quantity": 20},
                {"name": "Tyson Boneless Skinless Chicken Breasts", "unit": "pack", "perishable": True, "subcategory": "Chicken", "average_price": 9.99, "quantity": 24},
                {"name": "Tyson Chicken Nuggets", "unit": "bag", "perishable": True, "subcategory": "Chicken", "average_price": 6.99, "quantity": 30},
                {"name": "Tyson Grilled Chicken Strips", "unit": "pack", "perishable": True, "subcategory": "Chicken", "average_price": 7.99, "quantity": 22},
                {"name": "Tyson Any'tizers Buffalo Wings", "unit": "box", "perishable": True, "subcategory": "Chicken", "average_price": 8.49, "quantity": 18},
                {"name": "Tyson Air Fried Chicken Tenders", "unit": "box", "perishable": True, "subcategory": "Chicken", "average_price": 7.99, "quantity": 20},
                {"name": "Tyson Chicken Thighs", "unit": "pack", "perishable": True, "subcategory": "Chicken", "average_price": 6.99, "quantity": 24},
                {"name": "Tyson Ground Chicken", "unit": "pack", "perishable": True, "subcategory": "Chicken", "average_price": 5.99, "quantity": 26}
            ],
            "Smithfield": [
                {"name": "Smithfield Thick Cut Bacon", "unit": "pack", "perishable": True, "subcategory": "Pork", "average_price": 6.99, "quantity": 28},
                {"name": "Smithfield Center Cut Pork Chops", "unit": "pack", "perishable": True, "subcategory": "Pork", "average_price": 8.99, "quantity": 22},
                {"name": "Smithfield Marinated Pork Tenderloin", "unit": "pack", "perishable": True, "subcategory": "Pork", "average_price": 9.99, "quantity": 18},
                {"name": "Smithfield Spiral Ham", "unit": "pack", "perishable": True, "subcategory": "Pork", "average_price": 24.99, "quantity": 12},
                {"name": "Smithfield Baby Back Ribs", "unit": "pack", "perishable": True, "subcategory": "Pork", "average_price": 12.99, "quantity": 16},
                {"name": "Smithfield Breakfast Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 4.99, "quantity": 30},
                {"name": "Smithfield Ham Steaks", "unit": "pack", "perishable": True, "subcategory": "Pork", "average_price": 5.99, "quantity": 24},
                {"name": "Smithfield Italian Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 5.99, "quantity": 26}
            ],
            "Perdue": [
                {"name": "Perdue Fresh Whole Chicken", "unit": "pack", "perishable": True, "subcategory": "Chicken", "average_price": 7.99, "quantity": 18},
                {"name": "Perdue Boneless Skinless Chicken Breasts", "unit": "pack", "perishable": True, "subcategory": "Chicken", "average_price": 9.99, "quantity": 24},
                {"name": "Perdue Ground Chicken", "unit": "pack", "perishable": True, "subcategory": "Chicken", "average_price": 5.99, "quantity": 26},
                {"name": "Perdue Short Cuts Grilled Chicken", "unit": "pack", "perishable": True, "subcategory": "Chicken", "average_price": 6.99, "quantity": 22},
                {"name": "Perdue Perfect Portions Chicken", "unit": "pack", "perishable": True, "subcategory": "Chicken", "average_price": 8.99, "quantity": 20},
                {"name": "Perdue Chicken Drumsticks", "unit": "pack", "perishable": True, "subcategory": "Chicken", "average_price": 5.99, "quantity": 28},
                {"name": "Perdue Chicken Wings", "unit": "pack", "perishable": True, "subcategory": "Chicken", "average_price": 8.99, "quantity": 20},
                {"name": "Perdue Organic Chicken Thighs", "unit": "pack", "perishable": True, "subcategory": "Chicken", "average_price": 9.99, "quantity": 18}
            ],
            "Hormel": [
                {"name": "Hormel Black Label Bacon", "unit": "pack", "perishable": True, "subcategory": "Pork", "average_price": 6.99, "quantity": 28},
                {"name": "Hormel Natural Choice Deli Turkey", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 5.99, "quantity": 24},
                {"name": "Hormel Pepperoni", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 3.99, "quantity": 32},
                {"name": "Hormel Cure 81 Ham", "unit": "pack", "perishable": True, "subcategory": "Pork", "average_price": 8.99, "quantity": 20},
                {"name": "Hormel Natural Choice Roast Beef", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 6.99, "quantity": 22},
                {"name": "Hormel Canadian Bacon", "unit": "pack", "perishable": True, "subcategory": "Pork", "average_price": 5.99, "quantity": 26},
                {"name": "Hormel Party Tray Assortment", "unit": "tray", "perishable": True, "subcategory": "Deli Meats", "average_price": 12.99, "quantity": 16},
                {"name": "Hormel Spiced Ham", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 4.99, "quantity": 28}
            ],
            "Oscar Mayer": [
                {"name": "Oscar Mayer Beef Hot Dogs", "unit": "pack", "perishable": True, "subcategory": "Beef", "average_price": 4.99, "quantity": 30},
                {"name": "Oscar Mayer Turkey Bacon", "unit": "pack", "perishable": True, "subcategory": "Turkey", "average_price": 4.99, "quantity": 28},
                {"name": "Oscar Mayer Bologna", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 3.99, "quantity": 32},
                {"name": "Oscar Mayer Deli Fresh Turkey Breast", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 5.99, "quantity": 24},
                {"name": "Oscar Mayer Hard Salami", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 4.99, "quantity": 26},
                {"name": "Oscar Mayer Beef Bologna", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 3.99, "quantity": 32},
                {"name": "Oscar Mayer Uncured Hot Dogs", "unit": "pack", "perishable": True, "subcategory": "Beef", "average_price": 5.99, "quantity": 28},
                {"name": "Oscar Mayer Honey Ham", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 5.99, "quantity": 24}
            ],
            "Jennie-O": [
                {"name": "Jennie-O Lean Ground Turkey", "unit": "pack", "perishable": True, "subcategory": "Turkey", "average_price": 5.99, "quantity": 26},
                {"name": "Jennie-O Turkey Burgers", "unit": "pack", "perishable": True, "subcategory": "Turkey", "average_price": 6.99, "quantity": 22},
                {"name": "Jennie-O Turkey Bacon", "unit": "pack", "perishable": True, "subcategory": "Turkey", "average_price": 4.99, "quantity": 28},
                {"name": "Jennie-O Turkey Breast Roast", "unit": "pack", "perishable": True, "subcategory": "Turkey", "average_price": 9.99, "quantity": 18},
                {"name": "Jennie-O Turkey Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 4.99, "quantity": 28},
                {"name": "Jennie-O Turkey Franks", "unit": "pack", "perishable": True, "subcategory": "Turkey", "average_price": 3.99, "quantity": 32},
                {"name": "Jennie-O Turkey Breast Cutlets", "unit": "pack", "perishable": True, "subcategory": "Turkey", "average_price": 7.99, "quantity": 20},
                {"name": "Jennie-O Taco Seasoned Ground Turkey", "unit": "pack", "perishable": True, "subcategory": "Turkey", "average_price": 6.99, "quantity": 24}
            ],
            "Boar's Head": [
                {"name": "Boar's Head Ovengold Turkey Breast", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 8.99, "quantity": 20},
                {"name": "Boar's Head Black Forest Ham", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 9.99, "quantity": 18},
                {"name": "Boar's Head Genoa Salami", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 7.99, "quantity": 22},
                {"name": "Boar's Head Roast Beef", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 10.99, "quantity": 16},
                {"name": "Boar's Head Pepperoni", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 6.99, "quantity": 24},
                {"name": "Boar's Head Maple Glazed Turkey", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 9.99, "quantity": 18},
                {"name": "Boar's Head Pastrami", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 8.99, "quantity": 20},
                {"name": "Boar's Head Buffalo Style Chicken Breast", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 8.99, "quantity": 20}
            ],
            "Hebrew National": [
                {"name": "Hebrew National Beef Hot Dogs", "unit": "pack", "perishable": True, "subcategory": "Beef", "average_price": 5.99, "quantity": 28},
                {"name": "Hebrew National Quarter Pound Franks", "unit": "pack", "perishable": True, "subcategory": "Beef", "average_price": 6.99, "quantity": 24},
                {"name": "Hebrew National Beef Salami", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 7.99, "quantity": 22},
                {"name": "Hebrew National 97% Fat Free Beef Franks", "unit": "pack", "perishable": True, "subcategory": "Beef", "average_price": 5.99, "quantity": 26},
                {"name": "Hebrew National Beef Bologna", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 4.99, "quantity": 28},
                {"name": "Hebrew National Cocktail Franks", "unit": "pack", "perishable": True, "subcategory": "Beef", "average_price": 5.99, "quantity": 26}
            ],
            "Hillshire Farm": [
                {"name": "Hillshire Farm Smoked Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 4.99, "quantity": 30},
                {"name": "Hillshire Farm Deli Select Ham", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 5.99, "quantity": 26},
                {"name": "Hillshire Farm Lit'l Smokies", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 3.99, "quantity": 32},
                {"name": "Hillshire Farm Turkey Breast", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 5.99, "quantity": 24},
                {"name": "Hillshire Farm Polish Kielbasa", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 4.99, "quantity": 28},
                {"name": "Hillshire Farm Summer Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 6.99, "quantity": 22},
                {"name": "Hillshire Farm Bratwurst", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 5.99, "quantity": 26},
                {"name": "Hillshire Farm Roast Beef", "unit": "pack", "perishable": True, "subcategory": "Deli Meats", "average_price": 6.99, "quantity": 22}
            ],
            "Jimmy Dean": [
                {"name": "Jimmy Dean Original Pork Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 4.99, "quantity": 30},
                {"name": "Jimmy Dean Breakfast Sausage Links", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 4.99, "quantity": 28},
                {"name": "Jimmy Dean Turkey Sausage Patties", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 5.99, "quantity": 26},
                {"name": "Jimmy Dean Hot Sausage Roll", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 4.99, "quantity": 28},
                {"name": "Jimmy Dean Bacon Breakfast Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 5.99, "quantity": 24},
                {"name": "Jimmy Dean Fully Cooked Sausage Links", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 5.99, "quantity": 26},
                {"name": "Jimmy Dean Country Mild Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 4.99, "quantity": 28},
                {"name": "Jimmy Dean Premium Pork Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 5.99, "quantity": 24}
            ],
            "Butterball": [
                {"name": "Butterball Whole Turkey", "unit": "pack", "perishable": True, "subcategory": "Turkey", "average_price": 19.99, "quantity": 12},
                {"name": "Butterball Turkey Breast", "unit": "pack", "perishable": True, "subcategory": "Turkey", "average_price": 9.99, "quantity": 18},
                {"name": "Butterball Ground Turkey", "unit": "pack", "perishable": True, "subcategory": "Turkey", "average_price": 5.99, "quantity": 26},
                {"name": "Butterball Turkey Bacon", "unit": "pack", "perishable": True, "subcategory": "Turkey", "average_price": 4.99, "quantity": 28},
                {"name": "Butterball Turkey Burgers", "unit": "pack", "perishable": True, "subcategory": "Turkey", "average_price": 6.99, "quantity": 22},
                {"name": "Butterball Turkey Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage", "average_price": 4.99, "quantity": 28},
                {"name": "Butterball Smoked Turkey", "unit": "pack", "perishable": True, "subcategory": "Turkey", "average_price": 8.99, "quantity": 20},
                {"name": "Butterball Turkey Hot Dogs", "unit": "pack", "perishable": True, "subcategory": "Turkey", "average_price": 3.99, "quantity": 32}
            ],
            "Nathan's Famous": [
                {"name": "Nathan's Famous Beef Hot Dogs", "unit": "pack", "perishable": True, "subcategory": "Beef", "average_price": 5.99, "quantity": 28},
                {"name": "Nathan's Famous Beef Franks", "unit": "pack", "perishable": True, "subcategory": "Beef", "average_price": 5.99, "quantity": 26},
                {"name": "Nathan's Famous Cocktail Franks", "unit": "pack", "perishable": True, "subcategory": "Beef", "average_price": 4.99, "quantity": 30},
                {"name": "Nathan's Famous Skinless Beef Franks", "unit": "pack", "perishable": True, "subcategory": "Beef", "average_price": 5.99, "quantity": 26},
                {"name": "Nathan's Famous Cheddar Cheese Hot Dogs", "unit": "pack", "perishable": True, "subcategory": "Beef", "average_price": 6.99, "quantity": 24},
                {"name": "Nathan's Famous Quarter Pound Beef Franks", "unit": "pack", "perishable": True, "subcategory": "Beef", "average_price": 6.99, "quantity": 22}
            ]
        }
    },
    "Produce": {
        "subcategories": ["Fruits", "Vegetables", "Herbs", "Salad Greens", "Mushrooms", "Organic Produce", "Fresh-Cut Produce", "Sprouts"],
        "products": {
            "Dole": [
                {"name": "Dole Bananas", "unit": "bunch", "perishable": True, "subcategory": "Fruits", "average_price": 1.99, "quantity": 6},
                {"name": "Dole Pineapple Chunks", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce", "average_price": 3.99, "quantity": 16},
                {"name": "Dole Mixed Greens Salad", "unit": "bag", "perishable": True, "subcategory": "Salad Greens", "average_price": 2.99, "quantity": 8},
                {"name": "Dole Classic Coleslaw", "unit": "bag", "perishable": True, "subcategory": "Vegetables", "average_price": 2.49, "quantity": 14},
                {"name": "Dole Spring Mix", "unit": "container", "perishable": True, "subcategory": "Salad Greens", "average_price": 3.49, "quantity": 10},
                {"name": "Dole Caesar Salad Kit", "unit": "kit", "perishable": True, "subcategory": "Salad Greens", "average_price": 3.99, "quantity": 12},
                {"name": "Dole Chopped Asian Salad Kit", "unit": "kit", "perishable": True, "subcategory": "Salad Greens", "average_price": 3.99, "quantity": 12},
                {"name": "Dole Fresh-Cut Apple Slices", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce", "average_price": 2.99, "quantity": 8}
            ],
            "Fresh Express": [
                {"name": "Fresh Express Baby Spinach", "unit": "bag", "perishable": True, "subcategory": "Salad Greens", "average_price": 2.99, "quantity": 10},
                {"name": "Fresh Express Italian Salad Blend", "unit": "bag", "perishable": True, "subcategory": "Salad Greens", "average_price": 2.79, "quantity": 12},
                {"name": "Fresh Express Caesar Supreme Kit", "unit": "kit", "perishable": True, "subcategory": "Salad Greens", "average_price": 3.99, "quantity": 12},
                {"name": "Fresh Express Sweet Hearts", "unit": "container", "perishable": True, "subcategory": "Salad Greens", "average_price": 3.49, "quantity": 10},
                {"name": "Fresh Express Veggie Lovers", "unit": "bag", "perishable": True, "subcategory": "Salad Greens", "average_price": 2.99, "quantity": 12},
                {"name": "Fresh Express Mediterranean Salad", "unit": "kit", "perishable": True, "subcategory": "Salad Greens", "average_price": 3.99, "quantity": 12},
                {"name": "Fresh Express Butter Supreme", "unit": "bag", "perishable": True, "subcategory": "Salad Greens", "average_price": 2.79, "quantity": 12},
                {"name": "Fresh Express Green & Crisp", "unit": "bag", "perishable": True, "subcategory": "Salad Greens", "average_price": 2.99, "quantity": 12}
            ],
            "Earthbound Farm Organic": [
                {"name": "Earthbound Farm Organic Baby Spinach", "unit": "container", "perishable": True, "subcategory": "Organic Produce", "average_price": 3.99, "quantity": 8},
                {"name": "Earthbound Farm Organic Spring Mix", "unit": "container", "perishable": True, "subcategory": "Organic Produce", "average_price": 3.99, "quantity": 8},
                {"name": "Earthbound Farm Organic Baby Arugula", "unit": "container", "perishable": True, "subcategory": "Organic Produce", "average_price": 3.99, "quantity": 8},
                {"name": "Earthbound Farm Organic Power Greens", "unit": "container", "perishable": True, "subcategory": "Organic Produce", "average_price": 4.49, "quantity": 8},
                {"name": "Earthbound Farm Organic Baby Lettuce", "unit": "container", "perishable": True, "subcategory": "Organic Produce", "average_price": 3.99, "quantity": 8},
                {"name": "Earthbound Farm Organic Kale", "unit": "bunch", "perishable": True, "subcategory": "Organic Produce", "average_price": 2.99, "quantity": 10},
                {"name": "Earthbound Farm Organic Asian Salad Kit", "unit": "kit", "perishable": True, "subcategory": "Organic Produce", "average_price": 4.99, "quantity": 10},
                {"name": "Earthbound Farm Organic Mixed Baby Herbs", "unit": "container", "perishable": True, "subcategory": "Herbs", "average_price": 3.99, "quantity": 8}
            ],
            "Taylor Farms": [
                {"name": "Taylor Farms Mediterranean Crunch Chopped Kit", "unit": "kit", "perishable": True, "subcategory": "Salad Greens", "average_price": 3.99, "quantity": 12},
                {"name": "Taylor Farms Sweet Kale Chopped Kit", "unit": "kit", "perishable": True, "subcategory": "Salad Greens", "average_price": 3.99, "quantity": 12},
                {"name": "Taylor Farms Asian Chopped Salad", "unit": "kit", "perishable": True, "subcategory": "Salad Greens", "average_price": 3.99, "quantity": 12},
                {"name": "Taylor Farms Buffalo Ranch Chopped Kit", "unit": "kit", "perishable": True, "subcategory": "Salad Greens", "average_price": 3.99, "quantity": 12},
                {"name": "Taylor Farms Avocado Ranch Chopped Kit", "unit": "kit", "perishable": True, "subcategory": "Salad Greens", "average_price": 3.99, "quantity": 12},
                {"name": "Taylor Farms Diced Vegetables", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce", "average_price": 2.99, "quantity": 14},
                {"name": "Taylor Farms Stir Fry Kit", "unit": "kit", "perishable": True, "subcategory": "Fresh-Cut Produce", "average_price": 4.49, "quantity": 10},
                {"name": "Taylor Farms Garden Vegetable Tray", "unit": "tray", "perishable": True, "subcategory": "Fresh-Cut Produce", "average_price": 5.99, "quantity": 8}
            ],
            "Ocean Mist": [
                {"name": "Ocean Mist Fresh Artichokes", "unit": "pack", "perishable": True, "subcategory": "Vegetables", "average_price": 3.99, "quantity": 6},
                {"name": "Ocean Mist Brussels Sprouts", "unit": "bag", "perishable": True, "subcategory": "Vegetables", "average_price": 2.99, "quantity": 12},
                {"name": "Ocean Mist Fennel", "unit": "bulb", "perishable": True, "subcategory": "Vegetables", "average_price": 2.49, "quantity": 8},
                {"name": "Ocean Mist Romaine Hearts", "unit": "pack", "perishable": True, "subcategory": "Salad Greens", "average_price": 3.49, "quantity": 10},
                {"name": "Ocean Mist Fresh Asparagus", "unit": "bunch", "perishable": True, "subcategory": "Vegetables", "average_price": 3.99, "quantity": 8},
                {"name": "Ocean Mist Broccoli Crowns", "unit": "pack", "perishable": True, "subcategory": "Vegetables", "average_price": 2.99, "quantity": 12},
                {"name": "Ocean Mist Cauliflower", "unit": "head", "perishable": True, "subcategory": "Vegetables", "average_price": 2.99, "quantity": 8},
                {"name": "Ocean Mist Season & Steam Vegetables", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce", "average_price": 3.49, "quantity": 10}
            ],
            "Mann's": [
                {"name": "Mann's Broccoli & Carrots", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce", "average_price": 2.99, "quantity": 14},
                {"name": "Mann's Sugar Snap Peas", "unit": "pack", "perishable": True, "subcategory": "Vegetables", "average_price": 3.49, "quantity": 10},
                {"name": "Mann's Vegetable Medley", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce", "average_price": 3.49, "quantity": 12},
                {"name": "Mann's Power Blend", "unit": "pack", "perishable": True, "subcategory": "Salad Greens", "average_price": 3.99, "quantity": 10},
                {"name": "Mann's Rainbow Salad", "unit": "pack", "perishable": True, "subcategory": "Salad Greens", "average_price": 3.49, "quantity": 12},
                {"name": "Mann's Sunny Shores", "unit": "pack", "perishable": True, "subcategory": "Salad Greens", "average_price": 3.49, "quantity": 12},
                {"name": "Mann's Butternut Squash", "unit": "pack", "perishable": True, "subcategory": "Vegetables", "average_price": 3.99, "quantity": 8},
                {"name": "Mann's Veggie Rice Cauliflower", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce", "average_price": 3.99, "quantity": 10}
            ],
            "Green Giant Fresh": [
                {"name": "Green Giant Fresh Baby Carrots", "unit": "bag", "perishable": True, "subcategory": "Vegetables", "average_price": 1.99, "quantity": 16},
                {"name": "Green Giant Fresh Potato & Onion Medley", "unit": "pack", "perishable": True, "subcategory": "Vegetables", "average_price": 3.99, "quantity": 10},
                {"name": "Green Giant Fresh Cauliflower Crumbles", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce", "average_price": 3.49, "quantity": 12},
                {"name": "Green Giant Fresh Zucchini Spirals", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce", "average_price": 3.99, "quantity": 10},
                {"name": "Green Giant Fresh Sweet Corn", "unit": "pack", "perishable": True, "subcategory": "Vegetables", "average_price": 3.99, "quantity": 8},
                {"name": "Green Giant Fresh Brussels Sprouts", "unit": "bag", "perishable": True, "subcategory": "Vegetables", "average_price": 2.99, "quantity": 12},
                {"name": "Green Giant Fresh Vegetable Bowl", "unit": "bowl", "perishable": True, "subcategory": "Fresh-Cut Produce", "average_price": 4.49, "quantity": 8},
                {"name": "Green Giant Fresh Herb Roasting Mix", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce", "average_price": 3.99, "quantity": 10}
            ],
            "Driscoll's": [
                {"name": "Driscoll's Strawberries", "unit": "pack", "perishable": True, "subcategory": "Fruits", "average_price": 3.99, "quantity": 12},
                {"name": "Driscoll's Raspberries", "unit": "pack", "perishable": True, "subcategory": "Fruits", "average_price": 3.99, "quantity": 10},
                {"name": "Driscoll's Blackberries", "unit": "pack", "perishable": True, "subcategory": "Fruits", "average_price": 3.99, "quantity": 10},
                {"name": "Driscoll's Blueberries", "unit": "pack", "perishable": True, "subcategory": "Fruits", "average_price": 3.99, "quantity": 12},
                {"name": "Driscoll's Organic Strawberries", "unit": "pack", "perishable": True, "subcategory": "Organic Produce", "average_price": 4.99, "quantity": 10},
                {"name": "Driscoll's Mixed Berries Pack", "unit": "pack", "perishable": True, "subcategory": "Fruits", "average_price": 5.99, "quantity": 8},
                {"name": "Driscoll's Limited Edition Berries", "unit": "pack", "perishable": True, "subcategory": "Fruits", "average_price": 4.99, "quantity": 8},
                {"name": "Driscoll's Sweet Peak Berries", "unit": "pack", "perishable": True, "subcategory": "Fruits", "average_price": 4.99, "quantity": 8}
            ],
            "Del Monte Fresh": [
                {"name": "Del Monte Gold Pineapple", "unit": "piece", "perishable": True, "subcategory": "Fruits", "average_price": 3.99, "quantity": 6},
                {"name": "Del Monte Fresh Bananas", "unit": "bunch", "perishable": True, "subcategory": "Fruits", "average_price": 1.99, "quantity": 6},
                {"name": "Del Monte Fresh Cut Fruit Bowl", "unit": "bowl", "perishable": True, "subcategory": "Fresh-Cut Produce", "average_price": 3.99, "quantity": 10},
                {"name": "Del Monte Melon Medley", "unit": "pack", "perishable": True, "subcategory": "Fruits", "average_price": 4.99, "quantity": 8},
                {"name": "Del Monte Fresh Avocados", "unit": "pack", "perishable": True, "subcategory": "Fruits", "average_price": 4.99, "quantity": 4},
                {"name": "Del Monte Tropical Fruit Bowl", "unit": "bowl", "perishable": True, "subcategory": "Fresh-Cut Produce", "average_price": 3.99, "quantity": 10},
                {"name": "Del Monte Fresh Citrus Pack", "unit": "pack", "perishable": True, "subcategory": "Fruits", "average_price": 4.99, "quantity": 8},
                {"name": "Del Monte Fresh Cut Mango", "unit": "cup", "perishable": True, "subcategory": "Fresh-Cut Produce", "average_price": 3.49, "quantity": 10}
            ]
        }
    },
    "Frozen": {
        "subcategories": ["Ice Cream", "Frozen Meals", "Frozen Vegetables", "Frozen Desserts"],
        "products": {
            "Ben & Jerry's": [
                {"name": "Ben & Jerry's Chocolate Fudge Brownie Ice Cream", "subcategory": "Ice Cream"},
                {"name": "Ben & Jerry's Cherry Garcia Ice Cream", "subcategory": "Ice Cream"}
            ],
            "Stouffer's": [
                {"name": "Stouffer's Lasagna with Meat & Sauce", "subcategory": "Frozen Meals"},
                {"name": "Stouffer's Macaroni & Cheese", "subcategory": "Frozen Meals"}
            ],
            "Birds Eye": [
                {"name": "Birds Eye Steamfresh Broccoli Florets", "subcategory": "Frozen Vegetables"},
                {"name": "Birds Eye Voila! Garlic Chicken Meal", "subcategory": "Frozen Meals"}
            ],
            "Marie Callender's": [
                {"name": "Marie Callender's Dutch Apple Pie", "subcategory": "Frozen Desserts"},
                {"name": "Marie Callender's Chicken Pot Pie", "subcategory": "Frozen Meals"}
            ],
            "Haagen-Dazs": [
                {"name": "Haagen-Dazs Vanilla Ice Cream", "subcategory": "Ice Cream"},
                {"name": "Haagen-Dazs Chocolate Ice Cream", "subcategory": "Ice Cream"}
            ],
            "Lean Cuisine": [
                {"name": "Lean Cuisine Chicken Alfredo", "subcategory": "Frozen Meals"},
                {"name": "Lean Cuisine Spaghetti with Meat Sauce", "subcategory": "Frozen Meals"}
            ]
        }
    },
    "Snacks": {
        "subcategories": ["Chips", "Cookies", "Candy", "Nuts", "Popcorn"],
        "products": {
            "Lay's": [
                {"name": "Lay's Classic Potato Chips", "subcategory": "Chips"},
                {"name": "Lay's Sour Cream & Onion Chips", "subcategory": "Chips"}
            ],
            "Oreo": [
                {"name": "Oreo Original Cookies", "subcategory": "Cookies"},
                {"name": "Oreo Double Stuf Cookies", "subcategory": "Cookies"}
            ],
            "Hershey's": [
                {"name": "Hershey's Milk Chocolate Bar", "subcategory": "Candy"},
                {"name": "Hershey's Kisses", "subcategory": "Candy"}
            ],
            "Planters": [
                {"name": "Planters Salted Peanuts", "subcategory": "Nuts"},
                {"name": "Planters Honey Roasted Cashews", "subcategory": "Nuts"}
            ],
            "Orville Redenbacher's": [
                {"name": "Orville Redenbacher's Movie Theater Butter Popcorn", "subcategory": "Popcorn"},
                {"name": "Orville Redenbacher's SmartPop! Popcorn", "subcategory": "Popcorn"}
            ],
            "Pringles": [
                {"name": "Pringles Original", "subcategory": "Chips"},
                {"name": "Pringles Sour Cream & Onion", "subcategory": "Chips"},
                {"name": "Pringles BBQ", "subcategory": "Chips"}
            ]
        }
    },
    "Household": {
        "subcategories": ["Cleaning Supplies", "Paper Products", "Laundry Detergent", "Dish Soap"],
        "products": {
            "Clorox": [
                {"name": "Clorox Disinfecting Wipes", "subcategory": "Cleaning Supplies"},
                {"name": "Clorox Bleach", "subcategory": "Cleaning Supplies"},
                {"name": "Clorox ToiletWand", "subcategory": "Cleaning Supplies"},
                {"name": "Clorox Scentiva Multi-Surface Cleaner", "subcategory": "Cleaning Supplies"}
            ],
            "Bounty": [
                {"name": "Bounty Paper Towels", "subcategory": "Paper Products"},
                {"name": "Bounty Napkins", "subcategory": "Paper Products"},
                {"name": "Bounty Select-A-Size Paper Towels", "subcategory": "Paper Products"}
            ],
            "Tide": [
                {"name": "Tide PODS", "subcategory": "Laundry Detergent"},
                {"name": "Tide Liquid Laundry Detergent", "subcategory": "Laundry Detergent"},
                {"name": "Tide Powder Detergent", "subcategory": "Laundry Detergent"},
                {"name": "Tide Stain Remover", "subcategory": "Laundry Detergent"}
            ],
            "Dawn": [
                {"name": "Dawn Platinum Dish Soap", "subcategory": "Dish Soap"},
                {"name": "Dawn Powerwash Spray", "subcategory": "Dish Soap"},
                {"name": "Dawn Original Dishwashing Liquid", "subcategory": "Dish Soap"}
            ],
            "Lysol": [
                {"name": "Lysol Disinfectant Spray", "subcategory": "Cleaning Supplies"},
                {"name": "Lysol Toilet Bowl Cleaner", "subcategory": "Cleaning Supplies"},
                {"name": "Lysol All-Purpose Cleaner", "subcategory": "Cleaning Supplies"}
            ],
            "Swiffer": [
                {"name": "Swiffer WetJet", "subcategory": "Cleaning Supplies"},
                {"name": "Swiffer Dusters", "subcategory": "Cleaning Supplies"},
                {"name": "Swiffer Sweeper", "subcategory": "Cleaning Supplies"}
            ]
        }
    },
    "Health": {
        "subcategories": ["Vitamins", "Supplements", "First Aid", "Pain Relief"],
        "products": {
            "Nature Made": [
                {"name": "Nature Made Multivitamin Gummies", "subcategory": "Vitamins"},
                {"name": "Nature Made Vitamin C Tablets", "subcategory": "Vitamins"},
                {"name": "Nature Made Fish Oil Softgels", "subcategory": "Supplements"}
            ],
            "Centrum": [
                {"name": "Centrum Silver Multivitamin for Adults 50+", "subcategory": "Vitamins"},
                {"name": "Centrum Men Multivitamin", "subcategory": "Vitamins"},
                {"name": "Centrum Women Multivitamin", "subcategory": "Vitamins"}
            ],
            "Band-Aid": [
                {"name": "Band-Aid Adhesive Bandages (Star Wars Edition)", "subcategory": "First Aid"},
                {"name": "Band-Aid Hydro Seal Bandages", "subcategory": "First Aid"},
                {"name": "Band-Aid First Aid Kit", "subcategory": "First Aid"}
            ],
            "Tylenol": [
                {"name": "Tylenol Extra Strength Caplets", "subcategory": "Pain Relief"},
                {"name": "Tylenol PM Caplets", "subcategory": "Pain Relief"},
                {"name": "Tylenol Sinus Severe Daytime Caplets", "subcategory": "Pain Relief"}
            ],
            "Advil": [
                {"name": "Advil Liqui-Gels", "subcategory": "Pain Relief"},
                {"name": "Advil Tablets", "subcategory": "Pain Relief"},
                {"name": "Advil PM", "subcategory": "Pain Relief"}
            ],
            "Emergen-C": [
                {"name": "Emergen-C Vitamin C Drink Mix", "subcategory": "Supplements"},
                {"name": "Emergen-C Immune+ Gummies", "subcategory": "Supplements"}
            ]
        }
    },
    "Personal Care": {
        "subcategories": ["Shampoo", "Soap", "Toothpaste", "Deodorant", "Skincare"],
        "products": {
            "Pantene": [
                {"name": "Pantene Pro-V Daily Moisture Renewal Shampoo", "subcategory": "Shampoo"},
                {"name": "Pantene Miracle Rescue Deep Conditioner", "subcategory": "Shampoo"},
                {"name": "Pantene Gold Series Curl Defining Cream", "subcategory": "Shampoo"}
            ],
            "Dove": [
                {"name": "Dove Beauty Bar", "subcategory": "Soap"},
                {"name": "Dove Advanced Care Antiperspirant", "subcategory": "Deodorant"},
                {"name": "Dove Restoring Body Wash with Coconut Butter", "subcategory": "Soap"}
            ],
            "Colgate": [
                {"name": "Colgate Total Whitening Toothpaste", "subcategory": "Toothpaste"},
                {"name": "Colgate Optic White Toothpaste", "subcategory": "Toothpaste"},
                {"name": "Colgate 360° Toothbrush", "subcategory": "Toothpaste"}
            ],
            "Old Spice": [
                {"name": "Old Spice High Endurance Deodorant", "subcategory": "Deodorant"},
                {"name": "Old Spice Swagger Body Wash", "subcategory": "Soap"}
            ],
            "Neutrogena": [
                {"name": "Neutrogena Hydro Boost Water Gel", "subcategory": "Skincare"},
                {"name": "Neutrogena Oil-Free Acne Wash", "subcategory": "Skincare"},
                {"name": "Neutrogena Makeup Remover Cleansing Towelettes", "subcategory": "Skincare"}
            ],
            "Gillette": [
                {"name": "Gillette Fusion5 Razor", "subcategory": "Skincare"},
                {"name": "Gillette Shaving Cream", "subcategory": "Skincare"},
                {"name": "Gillette After Shave Gel", "subcategory": "Skincare"}
            ]
        }
    },
    "Canned Goods": {
        "subcategories": ["Canned Vegetables", "Canned Fruits", "Canned Soups", "Canned Meats"],
        "products": {
            "Campbell's": [
                {"name": "Campbell's Tomato Soup", "subcategory": "Canned Soups"},
                {"name": "Campbell's Chunky Chicken Noodle Soup", "subcategory": "Canned Soups"}
            ],
            "Del Monte": [
                {"name": "Del Monte Sliced Peaches", "subcategory": "Canned Fruits"},
                {"name": "Del Monte Green Beans", "subcategory": "Canned Vegetables"}
            ],
            "Hormel": [
                {"name": "Hormel Chili with Beans", "subcategory": "Canned Meats"},
                {"name": "Hormel Spam Classic", "subcategory": "Canned Meats"}
            ],
            "Progresso": [
                {"name": "Progresso Traditional Chicken Noodle Soup", "subcategory": "Canned Soups"},
                {"name": "Progresso Light Beef Pot Roast Soup", "subcategory": "Canned Soups"}
            ],
            "Green Giant": [
                {"name": "Green Giant Sweet Corn", "subcategory": "Canned Vegetables"},
                {"name": "Green Giant Green Beans", "subcategory": "Canned Vegetables"}
            ],
            "Libby's": [
                {"name": "Libby's Pumpkin", "subcategory": "Canned Vegetables"},
                {"name": "Libby's Corned Beef", "subcategory": "Canned Meats"}
            ]
        }
    },
    "Condiments": {
        "subcategories": ["Ketchup", "Mustard", "Mayonnaise", "Salad Dressings", "Spices"],
        "products": {
            "Heinz": [
                {"name": "Heinz Tomato Ketchup", "subcategory": "Ketchup"},
                {"name": "Heinz Yellow Mustard", "subcategory": "Mustard"}
            ],
            "French's": [
                {"name": "French's Classic Yellow Mustard", "subcategory": "Mustard"},
                {"name": "French's Crispy Fried Onions", "subcategory": "Spices"}
            ],
            "Hellmann's": [
                {"name": "Hellmann's Real Mayonnaise", "subcategory": "Mayonnaise"},
                {"name": "Hellmann's Light Mayonnaise", "subcategory": "Mayonnaise"}
            ],
            "Hidden Valley": [
                {"name": "Hidden Valley Original Ranch Dressing", "subcategory": "Salad Dressings"},
                {"name": "Hidden Valley Ranch Seasoning Mix", "subcategory": "Spices"}
            ],
            "McCormick": [
                {"name": "McCormick Ground Black Pepper", "subcategory": "Spices"},
                {"name": "McCormick Garlic Powder", "subcategory": "Spices"}
            ],
            "Tabasco": [
                {"name": "Tabasco Original Red Sauce", "subcategory": "Spices"},
                {"name": "Tabasco Green Jalapeño Sauce", "subcategory": "Spices"}
            ]
        }
    },
    "Pasta & Rice": {
        "subcategories": ["Pasta", "Rice", "Noodles", "Grains"],
        "products": {
            "Barilla": [
                {"name": "Barilla Spaghetti", "subcategory": "Pasta"},
                {"name": "Barilla Penne Pasta", "subcategory": "Pasta"}
            ],
            "Uncle Ben's": [
                {"name": "Uncle Ben's Ready Rice", "subcategory": "Rice"},
                {"name": "Uncle Ben's Long Grain & Wild Rice", "subcategory": "Rice"}
            ],
            "Ronzoni": [
                {"name": "Ronzoni Elbows", "subcategory": "Pasta"},
                {"name": "Ronzoni Lasagna Sheets", "subcategory": "Pasta"}
            ],
            "Quaker": [
                {"name": "Quaker Oats", "subcategory": "Grains"},
                {"name": "Quaker Instant Grits", "subcategory": "Grains"}
            ],
            "Minute Rice": [
                {"name": "Minute White Rice", "subcategory": "Rice"},
                {"name": "Minute Brown Rice", "subcategory": "Rice"}
            ]
        }
    },
    "Seafood": {
        "subcategories": ["Fish", "Shrimp", "Crab", "Lobster"],
        "products": {
            "Bumble Bee": [
                {"name": "Bumble Bee Chunk Light Tuna", "subcategory": "Fish"},
                {"name": "Bumble Bee Pink Salmon Pouch", "subcategory": "Fish"}
            ],
            "Chicken of the Sea": [
                {"name": "Chicken of the Sea Sardines", "subcategory": "Fish"},
                {"name": "Chicken of the Sea Chunk White Tuna in Water", "subcategory": "Fish"}
            ],
            "Gorton's": [
                {"name": "Gorton's Beer Battered Fish Fillets", "subcategory": "Fish"},
                {"name": "Gorton's Crunchy Breaded Fish Sticks", "subcategory": "Fish"}
            ],
            "SeaPak": [
                {"name": "SeaPak Shrimp Scampi", "subcategory": "Shrimp"},
                {"name": "SeaPak Jumbo Butterfly Shrimp", "subcategory": "Shrimp"}
            ]
        }
    },
    "Pet Supplies": {
        "subcategories": ["Dog Food", "Cat Food", "Pet Toys", "Pet Grooming"],
        "products": {
            "Purina": [
                {"name": "Purina Dog Chow", "subcategory": "Dog Food"},
                {"name": "Purina Cat Chow Complete Formula", "subcategory": "Cat Food"}
            ],
            "Pedigree": [
                {"name": "Pedigree Adult Dry Dog Food", "subcategory": "Dog Food"},
                {"name": "Pedigree Dentastix Treats", "subcategory": "Dog Food"}
            ],
            "Friskies": [
                {"name": "Friskies Seafood Sensations Dry Cat Food", "subcategory": "Cat Food"},
                {"name": "Friskies Lil' Soups Cat Food Topper", "subcategory": "Cat Food"}
            ],
            "Kong": [
                {"name": "Kong Classic Dog Toy", "subcategory": "Pet Toys"},
                {"name": "Kong Wubba Tug Toy", "subcategory": "Pet Toys"}
            ],
            "Blue Buffalo": [
                {"name": "Blue Buffalo Life Protection Formula", "subcategory": "Dog Food"},
                {"name": "Blue Buffalo Wilderness Cat Food", "subcategory": "Cat Food"}
            ]
        }
    }

}