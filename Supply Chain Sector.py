delivery_routes =[
    "Route Aiz",
    "Route Bax",
    "Nl Route",
    "Route Dil",
    "Route Es",
    "Nok Route",
    "Route Gp",
    "Route Hit",
    "Nop Route",
    "Route Jay",

]
print("1.Delivery_routes",delivery_routes)

#Add & Remove Routes
delivery_routes.append("Route Hit")
delivery_routes.remove("Route Gp")
print("2.After adding & removing:",delivery_routes)

#sort alphabeticaly & reverse
delivery_routes.sort()
delivery_routes.reverse()
print("3.Sorting and reversing alphabeticaly",delivery_routes)

#count routes starting with N

n_routes_count =sum(1 for route in delivery_routes if route.startswith("N"))
print(f"4.Number of routes starting with 'N:{n_routes_count}")

#list for long routes names

long_routes=[route for route in delivery_routes if len(route)>8]
print("5.long_routes",long_routes)