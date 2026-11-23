# Lab 01 Exercise 1: Road Trip Budgeter
def is_budget_sufficient(one_way_km,budget):
    total_distance = (one_way_km/10)* 2 # 10 km deblg, jdi prlu kasi bhagi 10 supaya dia kna kira 10 km sbg 1
    cost = total_distance * 2.00
    return cost <= budget

print(is_budget_sufficient(100,40))
print(is_budget_sufficient(100,39))