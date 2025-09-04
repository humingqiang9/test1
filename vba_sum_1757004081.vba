Sub SumCells()
    Dim rng As Range
    Dim sumTotal As Double
    
    ' Предположим, мы суммируем диапазон A1:A10 на активном листе
    Set rng = ActiveSheet.Range("A1:A10")
    
    sumTotal = Application.WorksheetFunction.Sum(rng)
    
    ' Выводим результат в ячейку B1
    ActiveSheet.Range("B1").Value = sumTotal
    
    MsgBox "Сумма ячеек A1:A10 равна: " & sumTotal
End Sub