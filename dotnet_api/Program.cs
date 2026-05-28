var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/ping", () => new {message = "pong"});
app.MapPost("/greet", (User user) =>
    Results.Ok(new { greeting = $"Hej {user.name}, du är {user.age} år gammal"})
 );

app.Run("http://0.0.0.0:8000");

public record User(string name, int age);

