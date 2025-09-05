Sub FormatExcelSheet()
    Dim ws As Worksheet
    Set ws = ActiveSheet
    
    ' Auto-fit rows and columns
    ws.Rows.AutoFit
    ws.Columns.AutoFit
    
    ' Format header row
    With ws.Range("A1:Z1")
        .Font.Bold = True
        .Font.Size = 12
        .Interior.Color = RGB(200, 200, 200)
        .Borders.LineStyle = xlContinuous
    End With
    
    ' Format data cells
    With ws.Range("A2:Z1000")
        .Font.Size = 10
        .Borders.LineStyle = xlDot
    End With
    
    ' Freeze the header row
    ws.Range("A2").Select
    ActiveWindow.FreezePanes = True
    
    ' Add a title
    ws.Range("A1").EntireRow.Insert
    ws.Range("A1").Value = "Formatted Data Report"
    ws.Range("A1").Font.Bold = True
    ws.Range("A1").Font.Size = 16
    ws.Range("A1:Z1").Merge
    
    MsgBox "Sheet formatting complete!"
End Sub