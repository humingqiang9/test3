Sub FormatSheet()

    Dim ws As Worksheet
    Set ws = ActiveSheet

    ' Format the header row
    With ws.Range("A1:D1")
        .Font.Bold = True
        .Font.Size = 12
        .Interior.Color = RGB(200, 200, 200) ' Light Gray
        .HorizontalAlignment = xlCenter
    End With

    ' Auto-fit columns
    ws.Columns("A:D").AutoFit

    ' Add a border around the entire data range
    ws.Range("A1:D10").Borders.LineStyle = xlContinuous
    ws.Range("A1:D10").Borders.Weight = xlThin

    ' Center align all data
    ws.Range("A2:D10").HorizontalAlignment = xlCenter

    MsgBox "Sheet formatted!"

End Sub