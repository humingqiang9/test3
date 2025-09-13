Sub FormatExcelSheet()
    ' Get the active worksheet
    Dim ws As Worksheet
    Set ws = ActiveSheet
    
    ' Format the header row
    With ws.Range("A1:E1")
        .Font.Bold = True
        .Font.Size = 12
        .Interior.Color = RGB(79, 129, 189) ' Blue background
        .Font.Color = RGB(255, 255, 255) ' White text
        .HorizontalAlignment = xlCenter
    End With
    
    ' Add some sample data
    ws.Cells(1, 1).Value = "Product"
    ws.Cells(1, 2).Value = "Q1"
    ws.Cells(1, 3).Value = "Q2"
    ws.Cells(1, 4).Value = "Q3"
    ws.Cells(1, 5).Value = "Q4"
    
    ' Add sample rows
    Dim i As Integer
    For i = 2 To 10
        ws.Cells(i, 1).Value = "Product " & i - 1
        ws.Cells(i, 2).Value = Int((1000 - 100 + 1) * Rnd + 100)
        ws.Cells(i, 3).Value = Int((1000 - 100 + 1) * Rnd + 100)
        ws.Cells(i, 4).Value = Int((1000 - 100 + 1) * Rnd + 100)
        ws.Cells(i, 5).Value = Int((1000 - 100 + 1) * Rnd + 100)
    Next i
    
    ' Auto-fit columns
    ws.Columns("A:E").AutoFit
    
    ' Add border to the entire data range
    ws.Range("A1:E10").Borders.LineStyle = xlContinuous
    
    ' Center the data
    ws.Range("B2:E10").HorizontalAlignment = xlCenter
    
    MsgBox "Sheet formatted successfully!"
End Sub