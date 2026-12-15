import java.time.LocalDate;

public class WineCatalogExample {
    public static void main(String[] args) {
        Wine wine = new Wine(
                "Cabernet Sauvignon",
                "Chateau Margaux",
                "France",
                LocalDate.of(2020, 5, 15)
        );

        wine.addNote("Deep ruby color with purple reflections");
        wine.addNote("Aroma of black currant, cherry and cedar wood");
        wine.addNote("Full-bodied with velvety tannins");

        System.out.println("Назва: " + wine.getName());
        System.out.println("Торгова марка: " + wine.getBrand());
        System.out.println("Країна: " + wine.getCountry());
        System.out.println("Дата розливу: " + wine.getBottlingDate());

        System.out.println(wine.getAllNotes());

        LocalDate today = LocalDate.now();
        int age = wine.calculateAging(today);
        System.out.println("Витримка на " + today + ": " + age + " років");
    }
}
