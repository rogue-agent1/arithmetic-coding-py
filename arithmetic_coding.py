#!/usr/bin/env python3
"""Arithmetic coding — near-optimal entropy compression."""
import sys
from collections import Counter
from decimal import Decimal, getcontext
getcontext().prec=50

def build_model(text):
    freq=Counter(text); total=len(text)
    probs={}; cumulative=Decimal(0)
    for ch in sorted(freq):
        p=Decimal(freq[ch])/Decimal(total)
        probs[ch]={"low":cumulative,"high":cumulative+p}
        cumulative+=p
    return probs

def encode(text, model):
    low=Decimal(0); high=Decimal(1)
    for ch in text:
        range_=high-low
        high=low+range_*model[ch]["high"]
        low=low+range_*model[ch]["low"]
    return (low+high)/2

def decode(value, model, length):
    result=[]
    for _ in range(length):
        for ch,prob in model.items():
            if prob["low"]<=value<prob["high"]:
                result.append(ch)
                range_=prob["high"]-prob["low"]
                value=(value-prob["low"])/range_
                break
    return "".join(result)

if __name__ == "__main__":
    text=sys.argv[1] if len(sys.argv)>1 else "abracadabra"
    model=build_model(text)
    encoded=encode(text,model)
    decoded=decode(encoded,model,len(text))
    entropy=sum(-Decimal(v)/Decimal(len(text))*Decimal(v/len(text)).ln()/Decimal(2).ln()
               for v in Counter(text).values())
    print(f"Text:    {text}")
    print(f"Encoded: {float(encoded):.15f}")
    print(f"Decoded: {decoded}")
    print(f"Match:   {text==decoded}")
