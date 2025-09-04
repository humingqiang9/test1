/**
 * Фильтрует список строк, оставляя только те, которые содержат заданную подстроку.
 *
 * @param strings Список строк для фильтрации.
 * @param substring Подстрока для поиска.
 * @return Новый список, содержащий только строки, включающие подстроку.
 */
fun filterStringsContaining(strings: List<String>, substring: String): List<String> {
    return strings.filter { it.contains(substring) }
}

/**
 * Фильтрует список строк, оставляя только те, длина которых больше заданного значения.
 *
 * @param strings Список строк для фильтрации.
 * @param minLength Минимальная длина строки.
 * @return Новый список, содержащий только строки длиннее minLength.
 */
fun filterStringsByMinLength(strings: List<String>, minLength: Int): List<String> {
    return strings.filter { it.length > minLength }
}