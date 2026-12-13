product_name = input('esme mahsool chist?:')
price = float(input('gheymate mahsool chande?:'))
discount = float(input('darsade takhfif chande?:'))

new_name = product_name.upper().replace(' ', '')

final_price = price - (discount / 100 * price)

print('gheymate nahaei mahsoole', new_name, 'baad az takhfif:', final_price)
