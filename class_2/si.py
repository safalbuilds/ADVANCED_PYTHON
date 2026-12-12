def SI(p, t, r):
    return p * t* r /100

def CI(p,t,r):
    return ((1+r/100)**t)*p

if __name__ == "__main__":
    p,t,r = 100000, 12, 4
    print(SI(p,t,r))
    print(CI(p,t,r))