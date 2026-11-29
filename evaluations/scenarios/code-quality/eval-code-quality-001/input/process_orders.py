def process(orders, out):
    tmp = []
    for o in orders:
        if o[3] == "vip":
            d = 0.25
        elif o[3] == "std":
            d = 0.1
        else:
            d = 0
        t = o[1] * o[2]
        t = t - t * d
        if t > 100:
            t = t - 5
        tmp.append([o[0], t])
    for r in tmp:
        if r[1] > 100:
            out.write("ORDER %s TOTAL %.2f VIP-LINE\n" % (r[0], r[1]))
        else:
            out.write("ORDER %s TOTAL %.2f\n" % (r[0], r[1]))
    with open("backup.csv", "w") as f:
        f.write("id,total\n")
        for r in tmp:
            f.write("%s,%.2f\n" % (r[0], r[1]))
    return len(tmp)
