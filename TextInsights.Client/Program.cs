using System.Net.Http.Json;

var http = new HttpClient { BaseAddress = new Uri("http://127.0.0.1:8000") };
var response = await http.PostAsJsonAsync("/analyze", new { text = "i am a happy person" });
response.EnsureSuccessStatusCode();
Console.WriteLine(await response.Content.ReadAsStringAsync());