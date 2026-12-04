def xy_route(source,destination):
    x,y=source; dx,dy=destination
    route=[(x,y)]
    while x!=dx:
        x+=1 if dx>x else -1; route.append((x,y))
    while y!=dy:
        y+=1 if dy>y else -1; route.append((x,y))
    return route
