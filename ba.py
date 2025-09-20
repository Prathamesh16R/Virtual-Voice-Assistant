from bardapi import  BardCookies

cookies={
    "__Secure-!PSID":"g.a000hgjAAaT5GstEFMQSvPkYNNXsWW3ABFx1S5VpImfpLVogkIWA20hjEHACI-JpbL1DC7lEAQACgYKAa0SAQASFQHGX2MiLfTA9NsTzd28Au7WQNoofhoVAUF8yKoyrJIXA78qFq6UP8B92ozL0076",
    "__Secure-!PSID":"sidts-CjEB7F1E_GjfUyB9M84tUKDZbwU8rg3ADTEVeAQGzgktePA0Eguqns2hSXCbueaI7OI4EAA",
    "__Secure-!PSID":"AKEyXzVcKiE0WpYvuRg3Kdj69W3GCdAWKqpRIv-gAHmx48mhn2FDvwFPy6_dggiQRVJ2xBtPxA"
}

bard=BardCookies(cookie_dict=cookies)
while 1:
    query=input(">> ")
    response=bard.get_answer(query)['content']
    print(response)


