def fib_cache(n: int) -> int:
    cache = {0:0, 1:1}
    
    def fib(n: int) -> int:
        if n < 0:
            raise ValueError('n is less than 0!')
        
        if n not in cache: 
            cache[n] = fib(n - 1) + fib(n - 2)
        return cache[n]

    return fib(n)