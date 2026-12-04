def get_sorted_ids(ids: list[int]):
    counter = 0
    dic = {}
    for id in ids: 
        if id in dic: 
            dic[id] += 1 
            continue
        dic[id] = 1

    dic = dict(sorted(dic.items(), key=lambda item: item[1]))
    return list(dic.keys())

def part_one(ids: list[int]): 
    out = 1
    sorted_ids = get_sorted_ids(ids)
    for id in sorted_ids[len(sorted_ids)-3:len(sorted_ids)]:
        out *= id 
    return out 

def part_two(ids: list[int]):
    out = 1 
    sorted_ids = get_sorted_ids(ids)
    for id in sorted_ids[0:3]:
        out *= id
    return out 