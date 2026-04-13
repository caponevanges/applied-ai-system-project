class RecommendationEngine:
    def __init__(self, menu):
        self.menu = menu

    def suggestItems(self, customer):
        """
        Simple RAG-style logic:
        1. Retrieve customer purchase history
        2. Find popular items in the same categories
        3. Return suggestions
        """

        suggestions = []

        # Retrieve past purchases
        past_categories = set()

        for transaction in customer.purchaseHistory:
            for item in transaction.items:
                past_categories.add(item.category)

        # Retrieve matching menu items
        for item in self.menu.items:
            if item.category in past_categories:
                if item.popularityRating >= 4:
                    suggestions.append(item)

        return suggestions