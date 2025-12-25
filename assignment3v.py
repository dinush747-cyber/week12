def analyze_fines(filename):
    genre_total = {}
    books = []
    with open(filename, "r") as file:
         for line in file:
            line = line.strip()
            if not line:
                 continue
            parts = line.split(",")
            if len(parts) == 4:
               try:
                   title = parts[0]
                   genre = parts[1]
                   days = int(parts[2])
                   fine_per_day = float(parts[3])
                   total = days * fine_per_day
                   genre_total[genre] = genre_total.get(genre, 0) + total
                   if days > 30:
                       books.append((title, days))       
               except (ValueError, IndexError):
                   continue
         return genre_total, books       

def save_fine_report(genre_totals, severe_books):
    with open('fine_report.txt', 'w') as file2:
        file2.write("GENRE FINE REVENUE\n")
        file2.write("------------------\n")
        for genre, total in genre_totals.items():
            file2.write(f"{genre}: ${total:.2f}\n")
        file2.write("\nSEVERE DELAYS (> 30 Days)\n")    
        file2.write("-------------------------\n")
        for data in severe_books:
            title, days = data
            file2.write(f"{title} ({days} days)\n")


genre_totals, severe_books = analyze_fines("overdue_log.txt")
save_fine_report(genre_totals, severe_books)        