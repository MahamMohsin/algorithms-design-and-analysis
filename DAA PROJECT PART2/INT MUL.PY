def karatsuba_multiply(x_str, y_str, depth=0):
    x_str = x_str.lstrip('0') or '0'
    y_str = y_str.lstrip('0') or '0'
    if x_str == '0' or y_str == '0':
        return '0'
    if len(x_str) < 10 or len(y_str) < 10:
        return str(int(x_str) * int(y_str))
    n = max(len(x_str), len(y_str))
    if n % 2 != 0:
        n += 1
    x_str = x_str.zfill(n)
    y_str = y_str.zfill(n)
    m = n // 2
    a = x_str[:m]
    b = x_str[m:]
    c = y_str[:m]
    d = y_str[m:]
    ac = karatsuba_multiply(a, c, depth+1)
    bd = karatsuba_multiply(b, d, depth+1)
    a_plus_b = str(int(a) + int(b))
    c_plus_d = str(int(c) + int(d))
    adbc = karatsuba_multiply(a_plus_b, c_plus_d, depth+1)
    ac_int = int(ac)
    bd_int = int(bd)
    adbc_int = int(adbc)
    middle = adbc_int - ac_int - bd_int
    product = ac_int * (10 ** (2 * (n - m))) + middle * (10 ** (n - m)) + bd_int
    return str(product)
