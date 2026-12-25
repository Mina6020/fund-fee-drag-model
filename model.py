def wealth(fee, years=20, gross=.06, start=100000):
    if not 0 <= fee < 1 or years < 0 or gross <= -1:
        raise ValueError("Invalid inputs")
    return start*((1+gross)*(1-fee))**years

def scenarios():
    return [wealth(f) for f in [0,.005,.01,.015,.02]]

if __name__ == "__main__":
    print(scenarios())
