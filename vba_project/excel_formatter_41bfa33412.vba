Sub FormatExcelSheet()
    ' This macro formats an Excel sheet with common formatting options
    
    Dim ws As Worksheet
    Set ws = ActiveSheet
    
    ' Format the header row
    With ws.Range("A1:E1")
        .Font.Bold = True
        .Font.Size = 12
        .Interior.Color = RGB(200, 200, 200)
        .Borders.LineStyle = xlContinuous
    End With
    
    ' Auto-fit columns
    ws.Columns("A:E").AutoFit
    
    ' Add a simple table style
    ws.ListObjects.Add(xlSrcRange, ws.Range("A1:E10"), , xlYes).Name = "FormattedTable"
    
    ' Add a title
    ws.Range("A1").EntireRow.Insert
    ws.Range("A1").Value = "Sales Data Report"
    ws.Range("A1").Font.Size = 16
    ws.Range("A1").Font.Bold = True
    
    MsgBox "Sheet formatting complete!"
End Sub