freelancers = {'name': 'Freelancing Shop', 'brian': 70, 'black knight': 20, 'biccus diccus': 100, 'grim reaper': 500, 'minstrel': -15}
antiques = {'name': 'Antique Shop', 'french castle': 400, 'wooden grail': 3, 'scythe': 150, 'catapult': 75, 'german joke': 5}
pet_shop = {'name': 'Pet Shop', 'blue parrot': 10, 'white rabbit': 5, 'newt': 2}

money = 1000
cart = {}

for shop in [freelancers, antiques, pet_shop]:
    print(f"\nYour money: {money} coins")
    buy_item = input(f'Welcome to {shop["name"]}! What do you want to buy: {list(shop.keys())[1:]} (type "exit" to go to the next shop): ').lower()

    if buy_item == 'exit':
        continue  # Vá para a próxima loja.

    if buy_item not in shop:
        print('Invalid item!')
        continue  # Volte para o início do loop se o item for inválido.

    item_price = shop[buy_item]

    if item_price <= money:
        cart[buy_item] = item_price
        money -= item_price
        buy_items = ", ".join(list(cart.keys()))
        print(f'You purchased {buy_item} for {item_price} coins. Money left: {money} coins.')
    else:
        print('Not enough money!')

    pay_now = input('Do you want to pay now? (yes/no): ').lower()
    if pay_now == 'yes':
        print(f'Payment successful. Money left: {money} coins.')
        cart.clear()  # Limpar o carrinho após o pagamento.

print(f'\nTotal items purchased: {", ".join(list(cart.keys()))}. Today it is all free. Have a nice day of mayhem!')
