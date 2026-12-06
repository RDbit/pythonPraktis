 if sum(priceproduct) > budget:
        print(f"the budget is to high your budget is only {budget}")
        continue
    if sum(priceproduct) < budget:
        print(f"the budget is right in exact {budget}")
        continue
        
    if sum(priceproduct) == budget:
        print(f"the budget is right in exact {budget}")
        continue