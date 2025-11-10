import java.util.Scanner;

public class ClassicalCiphers {

    public static String caesarEncrypt(String text, int shift) {
        StringBuilder result = new StringBuilder();
        for (char c : text.toCharArray()) {
            if (Character.isUpperCase(c)) {
                char encryptedChar = (char) (((c - 'A' + shift) % 26) + 'A');
                result.append(encryptedChar);
            } else if (Character.isLowerCase(c)) {
                char encryptedChar = (char) (((c - 'a' + shift) % 26) + 'a');
                result.append(encryptedChar);
            } else {
                result.append(c);
            }
        }
        return result.toString();
    }

    public static String monoalphabeticEncrypt(String text) {
        final String KEY = "QWERTYUIOPASDFGHJKLZXCVBNM";
        text = text.toUpperCase();
        StringBuilder result = new StringBuilder();
        for (char c : text.toCharArray()) {
            if (Character.isLetter(c)) {
                int index = c - 'A';
                result.append(KEY.charAt(index));
            } else {
                result.append(c);
            }
        }
        return result.toString();
    }

    public static String vigenereEncrypt(String text, String key) {
        StringBuilder result = new StringBuilder();
        text = text.toUpperCase();
        key = key.toUpperCase();
        int j = 0;

        for (char c : text.toCharArray()) {
            if (c >= 'A' && c <= 'Z') {
                int plainCharIndex = c - 'A';
                int keyCharIndex = key.charAt(j % key.length()) - 'A';

                int encryptedIndex = (plainCharIndex + keyCharIndex) % 26;
                char encryptedChar = (char) (encryptedIndex + 'A');

                result.append(encryptedChar);
                j++;
            } else {
                result.append(c);
            }
        }
        return result.toString();
    }

    public static String railFenceEncrypt(String text, int rails) {
        if (rails <= 1) return text;

        StringBuilder[] rail = new StringBuilder[rails];
        for (int i = 0; i < rails; i++) {
            rail[i] = new StringBuilder();
        }

        int dir = 1;
        int row = 0;

        for (char c : text.toCharArray()) {
            rail[row].append(c);
            row += dir;

            if (row == 0 || row == rails - 1) {
                dir *= -1;
            }
        }

        StringBuilder result = new StringBuilder();
        for (StringBuilder r : rail) {
            result.append(r);
        }

        return result.toString();
    }

    public static String vernamEncrypt(String text, String key) {
        text = text.toUpperCase();
        key = key.toUpperCase();
        StringBuilder result = new StringBuilder();

        for (int i = 0; i < text.length(); i++) {
            if (text.charAt(i) >= 'A' && text.charAt(i) <= 'Z') {
                int plainIndex = text.charAt(i) - 'A';
                int keyIndex = key.charAt(i) - 'A';

                int xorVal = plainIndex ^ keyIndex;

                char encryptedChar = (char) ((xorVal % 26) + 'A');

                result.append(encryptedChar);
            } else {
                result.append(text.charAt(i));
            }
        }
        return result.toString();
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        while (true) {
            System.out.println("\n===== Classical Cipher Menu =====");
            System.out.println("1. Caesar Cipher");
            System.out.println("2. Monoalphabetic Cipher");
            System.out.println("3. Vigenère (Polyalphabetic) Cipher");
            System.out.println("4. Rail Fence Cipher");
            System.out.println("5. Vernam Cipher (One-Time Pad)");
            System.out.println("6. Exit");

            System.out.print("Enter your choice (1-6): ");
            String choice = scanner.nextLine();

            String plaintext, key, ciphertext;
            int shift, rails;

            try {
                switch (choice) {
                    case "1":
                        System.out.print("Enter plaintext: ");
                        plaintext = scanner.nextLine();
                        System.out.print("Enter shift value: ");
                        shift = Integer.parseInt(scanner.nextLine());
                        ciphertext = caesarEncrypt(plaintext, shift);
                        System.out.println("\nCaesar Cipher");
                        System.out.println("Plaintext: " + plaintext);
                        System.out.println("Ciphertext: " + ciphertext);
                        break;

                    case "2":
                        System.out.print("Enter plaintext: ");
                        plaintext = scanner.nextLine();
                        ciphertext = monoalphabeticEncrypt(plaintext);
                        System.out.println("\nMonoalphabetic Cipher");
                        System.out.println("Plaintext: " + plaintext);
                        System.out.println("Ciphertext: " + ciphertext);
                        break;

                    case "3":
                        System.out.print("Enter plaintext: ");
                        plaintext = scanner.nextLine();
                        System.out.print("Enter key: ");
                        key = scanner.nextLine();
                        ciphertext = vigenereEncrypt(plaintext, key);
                        System.out.println("\nVigenère Cipher");
                        System.out.println("Plaintext: " + plaintext);
                        System.out.println("Key: " + key);
                        System.out.println("Ciphertext: " + ciphertext);
                        break;

                    case "4":
                        System.out.print("Enter plaintext: ");
                        plaintext = scanner.nextLine();
                        System.out.print("Enter number of rails: ");
                        rails = Integer.parseInt(scanner.nextLine());
                        ciphertext = railFenceEncrypt(plaintext, rails);
                        System.out.println("\nRail Fence Cipher");
                        System.out.println("Plaintext: " + plaintext);
                        System.out.println("Ciphertext: " + ciphertext);
                        break;

                    case "5":
                        System.out.print("Enter plaintext: ");
                        plaintext = scanner.nextLine();
                        System.out.print("Enter key (same length as plaintext): ");
                        key = scanner.nextLine();

                        String processedPlaintext = plaintext.toUpperCase().replaceAll("[^A-Z]", "");
                        String processedKey = key.toUpperCase().replaceAll("[^A-Z]", "");

                        if (processedKey.length() != processedPlaintext.length()) {
                            System.out.println("Error: Key length must match plaintext length! Only alphabetic characters are considered.");
                        } else {
                            ciphertext = vernamEncrypt(processedPlaintext, processedKey);
                            System.out.println("\nVernam Cipher (One-Time Pad)");
                            System.out.println("Plaintext: " + processedPlaintext);
                            System.out.println("Key: " + processedKey);
                            System.out.println("Ciphertext: " + ciphertext);
                        }
                        break;

                    case "6":
                        System.out.println("Exiting program...");
                        scanner.close();
                        return;

                    default:
                        System.out.println("Invalid choice! Please select a valid option.");
                }
            } catch (NumberFormatException e) {
                System.out.println("Error: Invalid number format entered for shift or rails. Please try again.");
            } catch (Exception e) {
                System.out.println("An unexpected error occurred: " + e.getMessage());
            }
        }
    }
}