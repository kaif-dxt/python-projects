def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg,end=" ")
    print()
    if "apt" in kwargs:
        print(f"{kwargs.get('street')},{kwargs.get('zip')},{kwargs.get('apt')}")
    elif "pobox" in kwargs:
        print(f"{kwargs.get('street')},{kwargs.get('zip')},{kwargs.get('pobox')}")
    else:
        print(f"{kwargs.get('street')},{kwargs.get('zip')}")
    print(f"{kwargs.get('zip')},{kwargs.get('state')},{kwargs.get('country')}")
shipping_label("Dr.","Kenzo","Tenma",
               street="120",
               pobox="5",
               zip="42",
               state="Frankfurt",
               country="Deutschland")