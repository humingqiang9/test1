Attribute VB_Name = "ModuleSum"
' Функция для вычисления суммы диапазона ячеек
Function SumRange(rng As Range) As Double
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

    SumRange = total
End Function