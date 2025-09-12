import java.util.UUID;

public class GenerateRandomJavaFilename {
    public static void main(String[] args) {
        String randomFilename = "HelloWorld_" + UUID.randomUUID().toString().replace("-", "").substring(0, 8) + ".java";
        System.out.println(randomFilename);
    }
}