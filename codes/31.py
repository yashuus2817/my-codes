# Demonstrate various methods on string objects

vals = ' rvr and jc college of engineering '

print(vals.count('rvr'))
print(vals.endswith('g'))
print(vals.startswith('rvr'))
print('#'.join(vals))
print(vals.index('j'))
print(vals.find('r'))
print(vals.rfind('r'))
print(vals.replace('rvr', 'RVR'))
print(vals.strip())
print(vals.rstrip())
print(vals.lstrip())
print(vals.split())
print(vals.lower())
print(vals.upper())
