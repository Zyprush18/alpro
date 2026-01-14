# ==========================================
# Mini Project Week 8
# Sistem Pemesanan Kopi Kampus (CLI)
# Nama  : Muh. Zulhaji
# NIM   : 22515047
# Kelas : 1B
# Prodi : Sistem dan Teknologi Informasi
# ==========================================

menus = {
    1: {'name': 'Americano', 'price': 18000},
    2: {'name': 'Latte', 'price': 22000},
    3: {'name': 'Cappuccino', 'price': 24000},
    4: {'name': 'Matcha', 'price': 25000},
    5: {'name': 'Chocolate', 'price': 23000}
}

id_menu = 0

size = { 
    's': 0,
    'm': 3000,
    'l': 6000
}

order = []

def orderMenu():
      menu = []
      name = input('Masukkan Nama Pelanggan: ')
      while name.strip() == '':
           print('Nama Pelanggan Tidak Boleh Kosong\n')
           name = input('Masukkan Nama Pelanggan: ')


      while True:
            print(f"{('='* 20)} Daftar Menu {('='* 20)}")
            print(("{:<15}|"*3).format('ID', 'Menu', 'Price'))
            print("-"*48)
            for i in menus:
                 price = f"Rp. {menus[i]['price']}"
                 print(("{:<15}|"*3).format(i, menus[i]['name'], price))

            id_menu = input('\nMasukkan Nomor Menu (1-5): ')
            if id_menu not in ['1','2','3','4','5']:
                 print('Mohon Masukkan Nomor Menu Yaitu Antara Nomor 1-5')
                 continue


            ukuran = input('Masukkan Ukuran Gelas Pelanggan (S/M/L): ').lower()
            if ukuran not in size:
                 print(f'Tidak Ada Ukuran Gelas {ukuran}, Mohon Pilih Antara Ukuran S,M atau L')
                 continue

            jumlah = int(input('Masukkan Jumlah Pesanan (1 - 20): '))

            if jumlah < 1 or jumlah > 20:
                 print('Maksimal Pesanan Permenu 1 - 20 gelas')
                 continue

            data_menu = {
                  'id_menu':float(id_menu),
                  'ukuran': ukuran,
                  'jumlah': jumlah
            }
            menu.append(data_menu)
            is_add_menu = input('Tambah Menu (Y/N): ')
            if is_add_menu.lower() == 'n' :
                  break 


      is_member = True if input('Apakah Pelanggan Member (Y/N): ').lower() == 'y' else False

      data = {
            'name': name,
            'menu': menu,
            'is_member': is_member
      }

      return data

def Discount(subtotal, is_member):
      diskon = 0
      if subtotal >= 100000 and is_member:
          diskon = 15
      elif is_member:
          diskon = 10
      elif subtotal >= 100000:
          diskon = 5
      total = subtotal - (subtotal * diskon) / 100

      return total,diskon

def addOrder(id,nama, menu, is_member):
      name_menu = []
      subtotal = 0
      for i in menu:
         name_menu.append({
              'name_menu': menus[i['id_menu']]['name'],
              'size': i['ukuran'],
              'qty': i['jumlah']
         })

         subtotal += (menus[i['id_menu']]['price'] + size[i['ukuran']]) * i['jumlah']

      total,diskon = Discount(subtotal, is_member)
      data =  {
            'id': id,
            'name': nama,
            'menu': name_menu,
            'diskon': f'{diskon}%',
            'member': is_member,
            'subtotal': subtotal,
            'total': total
      }

      order.append(data)

      print('\nBerhasil Menambahkan Pesanan baru\n')

def showOrder(data):
     print((" {:<20}|"*9).format('ID', 'Nama', 'Menu', 'Size', 'Qty', 'Subtotal', 'Member', 'Diskon', 'Total'))
     print('-'* (22 * 9))
     for i in data:
            total = 'Rp. {:,.2f}'.format(i['total'])
            subtotal = 'Rp. {:,.2f}'.format(i['subtotal'])
            print((" {:<20}|"*9).format(i['id'], i['name'], i['menu'][0]['name_menu'], i['menu'][0]['size'].upper(), i['menu'][0]['qty'], subtotal, 'Yes' if i['member'] else 'No',i['diskon'], total))
            for j in i['menu'][1:]:
                print((" {:<20}|"*9).format("", "", j['name_menu'], j['size'].upper(), j['qty'], "","","",""))
            print('-'* (22 * 9))
                             
def searchOrder(search_id):
       orderan = []
       match search_id:
            case 1:
                  name = input('Cari nama: ')
                  for i in order:
                        if name.lower() in i['name'].lower():
                              orderan.append(i)
            case 2:
                  id = int(input('Cari Id: '))
                  for i in order:
                        if id in [i['id']]:
                              orderan.append(i)
            
       return orderan


def recapOrder():
     jumlah_orderan = len(order)
     total_pendapatan = 0
     total_gelas = 0
     pendapatan = {
          'terkecil': {
               'id': order[0]['id'],
               'name': order[0]['name'],
               'total': order[0]['total']
          },
          'terbesar': {
               'id': order[0]['id'],
               'name': order[0]['name'],
               'total': order[0]['total']
          }
     }

     for i in order:
          total_pendapatan+= i['total']

          if i['total'] < pendapatan['terkecil']['total']:
               pendapatan['terkecil']['total'] = i['total']
               pendapatan['terkecil']['id'] = i['id']
               pendapatan['terkecil']['name'] = i['name']

          if i['total'] > pendapatan['terbesar']['total']:
               pendapatan['terbesar']['total'] = i['total']
               pendapatan['terbesar']['id'] = i['id']
               pendapatan['terbesar']['name'] = i['name']

          for j in i['menu']:
               total_gelas += j['qty']

     rata_rata = total_pendapatan / jumlah_orderan

     print(f'Jumlah Transaksi: {jumlah_orderan}')
     print('Total Pendapatan: Rp. {:,.2f}'.format(total_pendapatan))
     print('Total Pendapatan: Rp. {:,.2f}'.format(rata_rata))
     print(f'Transaksi Terbesar: ID ({pendapatan["terbesar"]['id']}) - {pendapatan["terbesar"]['name']}')
     print(f'Transaksi Terkecil: ID ({pendapatan["terkecil"]['id']}) - {pendapatan["terkecil"]['name']}')
     print(f'Jumlah Gelas Terjual: {total_gelas} gelas \n')
           
def sortedOrder(sorted_id):
      order_list = order.copy()
      match sorted_id:
          case 1:
               order_list.sort(key=lambda x: x['total'], reverse=True)
          case 2:
               order_list.sort(key=lambda x: x['name'].lower())
          case 3:
               order_list.sort(key=lambda x: sum(i['qty'] for i in x['menu']), reverse=True)

      return order_list             
     
while True:
    print(f'\n {'='*20} Sistem Pemesanan & Rekap Penjualan “Kopi Kampus” {'='*20} \n')

    print('''Silahkan pilih mau menjalankan menu yang mana:
          1. Tambah Pesanan 
          2. Lihat Daftar Pesanan (Hari ini)
          3. Cari Pesanan
          4. Rekap Penjualan Harian
          5. Urutkan Pesanan
          0. Keluar
''')
    no_menu = input('pilih berdasarkan angka: ').strip()
    if no_menu not in ['0','1','2','3','4','5']:
         print('Mohon Pilih Menu Antara Nomor 1 - 5')
         continue

    match int(no_menu):
        case 1:
            id_menu += 1
            input_data = orderMenu()
            addOrder(id_menu,input_data['name'], input_data['menu'], input_data['is_member'])

        case 2:
              print(f'\n {'='*20} List Order Today {'='*20} \n')

              showOrder(order)
              print('\n')

        case 3:
            print(f'\n {'='*20} se Order By {'='*20} \n')

            print('''\nSilahkan pilih mau Cari berdasarkan:
          1. Nama 
          2. Lihat Daftar Pesanan (Hari ini)
''')
             
            search_id = int(input('Pilih (1/2): '))
            if search_id not in [1,2]:
                 print('Mohon Pilih Menu Antar 1 atau 2\n')
                 continue

            data = searchOrder(search_id)
            showOrder(data)          

        case 4:
            print(f'\n {'='*20} Recap Order Today {'='*20} \n')

            recapOrder()

        case 5:
            print(f'\n {'='*20} Sorted Order (Today) {'='*20} \n')

            print('''\nSilahkan pilih mau Urutkan berdasarkan:
          1. Total Bayar Tertinggi -> Terendah 
          2. Nama Pelanggan A -> z
          3. Qty Terbanyak -> Tersedikit
''')
            sorted_id = int(input('Pilih Salah Satu (1-3): '))
            if sorted_id not in [1,2,3]:
                 print('Mohon Pilih Menu Antar 1,2 atau 3\n')
                 continue

            data = sortedOrder(sorted_id)
            
            showOrder(data)
        case 0:
              break