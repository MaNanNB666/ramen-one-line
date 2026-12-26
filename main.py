LINE = 'Chilli-garlic oil 30s, miso+soy+1 tbsp peanut butter in 500ml water, noodles 2 min, 6½-min egg: fake 8-hour broth.'

print(LINE)
try:
    import os
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt','w').write(LINE+'\n')
except OSError:
    pass
