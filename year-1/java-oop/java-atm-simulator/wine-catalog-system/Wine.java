import java.time.LocalDate;
import java.time.Period;
import java.util.ArrayList;
import java.util.List;

public class Wine {
    private String name;
    private String brand;
    private String country;
    private LocalDate bottlingDate;
    private List<String> notes;

    public Wine() {
        this.notes = new ArrayList<>();
    }

    public Wine(String name, String brand, String country, LocalDate bottlingDate) {
        this();
        this.name = name;
        this.brand = brand;
        this.country = country;
        this.bottlingDate = bottlingDate;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public String getBrand() {
        return brand;
    }

    public void setBrand(String brand) {
        this.brand = brand;
    }

    public String getCountry() {
        return country;
    }

    public void setCountry(String country) {
        this.country = country;
    }

    public LocalDate getBottlingDate() {
        return bottlingDate;
    }

    public void setBottlingDate(LocalDate bottlingDate) {
        this.bottlingDate = bottlingDate;
    }

    public List<String> getNotes() {
        return new ArrayList<>(notes);
    }

    public void setNotes(List<String> notes) {
        this.notes = notes != null ? new ArrayList<>(notes) : new ArrayList<>();
    }

    public void addNote(String note) {
        if (note != null && !note.trim().isEmpty()) {
            this.notes.add(note.trim());
        }
    }

    public String getAllNotes() {
        return String.join("\n", notes);
    }

    public int calculateAging(LocalDate currentDate) {
        if (bottlingDate == null || currentDate == null || currentDate.isBefore(bottlingDate)) {
            return 0;
        }
        return Period.between(bottlingDate, currentDate).getYears();
    }

    @Override
    public String toString() {
        return String.format(
                "Wine{name='%s', brand='%s', country='%s', bottlingDate=%s}",
                name, brand, country, bottlingDate
        );
    }
}
