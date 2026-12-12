class Policy:

    def __init__(self, policy_number, customer_id, premium):
        self.policy_number = policy_number
        self.customer_id = customer_id
        self.premium = premium

    def calculate_premium(self):
        return self.premium