import java.awt.*;
import java.util.*;
import javax.swing.*;

public class ATMSimulator extends JFrame {
    private final Map<Integer, Integer> atmNotes;
    private final JTextField amountField;
    private final JTextArea resultArea;

    private ATMSimulator() {
        atmNotes = new HashMap<>();
        atmNotes.put(200, 10);
        atmNotes.put(100, 10);
        atmNotes.put(50, 10);
        atmNotes.put(20, 10);
        atmNotes.put(10, 10);

        setTitle("ATMSimulator");
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setSize(400, 400);
        setLayout(new BorderLayout());

        JPanel inputPanel = new JPanel();
        inputPanel.add(new JLabel("Сума для видачі."));
        amountField = new JTextField(10);
        inputPanel.add(amountField);
        JButton withdrawButton = new JButton("Видати");
        inputPanel.add(withdrawButton);
        add(inputPanel, BorderLayout.NORTH);

        resultArea = new JTextArea();
        resultArea.setEditable(false);
        add(new JScrollPane(resultArea), BorderLayout.CENTER);

        withdrawButton.addActionListener(e -> processWithdrawal());

        setVisible(true);
    }

    private void processWithdrawal() {
        int requestedAmount;
        try {
            requestedAmount = Integer.parseInt(amountField.getText().trim());
            if (requestedAmount <= 0) {
                showMessage("Введіть додатню суму.", "Помилка", JOptionPane.ERROR_MESSAGE);
                return;
            }
        } catch (NumberFormatException ex) {
            showMessage("Некоректне число. Введіть ціле число.", "Помилка", JOptionPane.ERROR_MESSAGE);
            return;
        }

        int totalCash = atmNotes.entrySet().stream()
                .mapToInt(entry -> entry.getKey() * entry.getValue())
                .sum();

        if (totalCash < requestedAmount) {
            showMessage("""
                        \u041d\u0435\u0434\u043e\u0441\u0442\u0430\u0442\u043d\u044c\u043e \u043a\u043e\u0448\u0442\u0456\u0432 \u0443 \u0431\u0430\u043d\u043a\u043e\u043c\u0430\u0442\u0456.
                        \u0414\u043e\u0441\u0442\u0443\u043f\u043d\u043e""" + totalCash + "грн.", "Помилка", JOptionPane.WARNING_MESSAGE);
            return;
        }

        Map<Integer, Integer> tempNotes = new HashMap<>(atmNotes);
        Map<Integer, Integer> dispensed = new TreeMap<>(Collections.reverseOrder());
        int remaining = requestedAmount;

        java.util.List<Integer> denominations = new ArrayList<>(atmNotes.keySet());
        denominations.sort(Collections.reverseOrder());

        for (int denom : denominations) {
            int available = tempNotes.get(denom);
            int needed = remaining / denom;
            int take = Math.min(available, needed);
            if (take > 0) {
                dispensed.put(denom, take);
                remaining -= take * denom;
                tempNotes.put(denom, available - take);
            }
        }

        if (remaining == 0) {
            atmNotes.clear();
            atmNotes.putAll(tempNotes);
            StringBuilder sb = new StringBuilder("Видано" + requestedAmount + "грн:\n");
            for (Map.Entry<Integer, Integer> entry : dispensed.entrySet()) {
                sb.append(entry.getValue()).append(" x ").append(entry.getKey()).append(" грн\n");
            }
            sb.append("\nЗалишок у банкоматі:\n");
            for (Map.Entry<Integer, Integer> entry : atmNotes.entrySet()) {
                if (entry.getValue() > 0) {
                    sb.append(entry.getValue()).append(" x ").append(entry.getKey()).append("грн\n");
                }
            }
            resultArea.setText(sb.toString());
            showMessage("Операцію виконано успішно!", "Успіх", JOptionPane.INFORMATION_MESSAGE);
        } else {
            showMessage("""
                        \u041d\u0435\u043c\u043e\u0436\u043b\u0438\u0432\u043e \u0432\u0438\u0434\u0430\u0442\u0438 \u0442\u043e\u0447\u043d\u0443 \u0441\u0443\u043c\u0443 \u043d\u0430\u044f\u0432\u043d\u0438\u043c\u0438 \u043a\u0443\u043f\u044e\u0440\u0430\u043c\u0438.
                        \u0421\u043f\u0440\u043e\u0431\u0443\u0439\u0442\u0435 \u0456\u043d\u0448\u0443 \u0441\u0443\u043c\u0443.""", "Помилка", JOptionPane.ERROR_MESSAGE);
        }
        amountField.setText("");
    }

    private void showMessage(String msg, String title, int type) {
        JOptionPane.showMessageDialog(this, msg, title, type);
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(ATMSimulator::new);
    }
}