def groupBy(data):
    output = {}
    for item in data:
        dep = item["department"]
        if dep in output:
            output[dep].append(item["name"])
            # print(output)
        else:
            output[dep] = [item["name"]]
            # print(output)

    print(output)

students = [
    {"name":"A","department":"Python","mark":85},
    {"name":"B","department":"Java","mark":72},
    {"name":"C","department":"Python","mark":91},
    {"name":"D","department":"Java","mark":68},
    {"name":"E","department":"Python","mark":78}
    
]


groupBy(students)