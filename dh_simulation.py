def diffie_hellman_demo():

    p = 23
    g = 5

    alice_private = 6
    bob_private = 15

    A = (g ** alice_private) % p
    B = (g ** bob_private) % p

    alice_key = (B ** alice_private) % p
    bob_key = (A ** bob_private) % p

    print("\nNormal Key Exchange")
    print("Alice Shared Key:", alice_key)
    print("Bob Shared Key:", bob_key)

    attacker_private = 13

    fake_A = (g ** attacker_private) % p
    fake_B = (g ** attacker_private) % p

    alice_fake_key = (fake_B ** alice_private) % p
    bob_fake_key = (fake_A ** bob_private) % p

    print("\nMITM Scenario")
    print("Alice thinks key is:", alice_fake_key)
    print("Bob thinks key is:", bob_fake_key)