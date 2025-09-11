Function SumRange(rng As Range) As Double
    ' Эта функция вычисляет сумму всех ячеек в заданном диапазоне
    Dim cell As Range
    Dim total As Double
    total = 0
    
    ' Перебираем каждую ячейку в диапазоне
    For Each cell In rng
        ' Проверяем, является ли значение числом
        If IsNumeric(cell.Value) Then
            total = total + cell.Value
        End If
    Next cell
    
    ' Возвращаем итоговую сумму
    SumRange = total
End Function