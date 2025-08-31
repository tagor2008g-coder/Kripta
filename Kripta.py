from tkinter import *
from tkinter import ttk
from tkinter import messagebox as mb
import requests


def update_b_label(event):
    # Получаем полное название криптовалюты из словаря и обновляем метку
    code = base_combobox.get()
    if code:  # Проверяем, что что-то выбрано
        name = crypto_currencies[code]
        b_label.config(text=name)


def update_t_label(event):
    # Получаем полное название фиатной валюты из словаря и обновляем метку
    code = target_combobox.get()
    if code:  # Проверяем, что что-то выбрано
        name = fiat_currencies[code]
        t_label.config(text=name)


def exchange():
    target_code = target_combobox.get()
    base_code = base_combobox.get()

    if target_code and base_code:
        try:
            # Правильный API запрос для CoinGecko
            # Преобразуем код криптовалюты в ID для API
            crypto_id_map = {
                "BTC": "bitcoin",
                "ETH": "ethereum",
                "SOL": "solana",
                "POL": "matic-network",  # MATIC/POL
                "OPENVPP": "openvpp"
            }

            crypto_id = crypto_id_map.get(base_code)
            if not crypto_id:
                mb.showerror("Ошибка", f"Криптовалюта {base_code} не поддерживается")
                return

            # Делаем запрос к API
            response = requests.get(
                f'https://api.coingecko.com/api/v3/simple/price?ids={crypto_id}&vs_currencies={target_code.lower()}')
            response.raise_for_status()
            data = response.json()

            if crypto_id in data:
                exchange_rate = data[crypto_id][target_code.lower()]
                crypto_name = crypto_currencies[base_code]
                fiat_name = fiat_currencies[target_code]
                mb.showinfo("Курс обмена криптовалют", f"1 {crypto_name} = {exchange_rate:.2f} {fiat_name}")
            else:
                mb.showerror("Ошибка", f"Данные для {base_code} не найдены")

        except Exception as e:
            mb.showerror("Ошибка", f"Ошибка API: {e}")
    else:
        mb.showwarning("Внимание", "Выберите криптовалюту и целевую валюту")


# Словарь криптовалют
crypto_currencies = {
    "BTC": "Bitcoin",
    "ETH": "Ethereum",
    "SOL": "Solana",
    "POL": "Polygon (ex-MATIC)",
    "OPENVPP": "OpenVPP"
}

# Словарь фиатных валют
fiat_currencies = {
    "USD": "Доллар США",
    "EUR": "Евро",
    "RUB": "Российский рубль",
    "GBP": "Фунт стерлингов",
    "CNY": "Китайский юань"
}

# Создание графического интерфейса
window = Tk()
window.title("Курс обмена криптовалют")
window.geometry("450x400")

# Криптовалюта (только криптовалюты)
Label(text="Криптовалюта:").pack(padx=10, pady=5)
base_combobox = ttk.Combobox(values=list(crypto_currencies.keys()))
base_combobox.set("")  # ПУСТОЕ ПОЛЕ ПРИ ЗАПУСКЕ
base_combobox.pack(padx=10, pady=5)
base_combobox.bind("<<ComboboxSelected>>", update_b_label)

b_label = ttk.Label(text="Выберите криптовалюту")
b_label.pack(padx=10, pady=10)

# Целевая валюта (только фиатные валюты)
Label(text="Целевая валюта:").pack(padx=10, pady=5)
target_combobox = ttk.Combobox(values=list(fiat_currencies.keys()))
target_combobox.set("")  # ПУСТОЕ ПОЛЕ ПРИ ЗАПУСКЕ
target_combobox.pack(padx=10, pady=5)
target_combobox.bind("<<ComboboxSelected>>", update_t_label)

t_label = ttk.Label(text="Выберите валюту")
t_label.pack(padx=10, pady=10)

Button(text="Получить курс обмена", command=exchange).pack(padx=10, pady=20)

window.mainloop()