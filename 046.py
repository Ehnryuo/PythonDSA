from time import sleep
for i in range(10, -1, -1):
    print(i, '...')
    sleep(1)
    if i == 0:
        print('!!!!!!')
print('Feliz ano novo!!!!!!!!')