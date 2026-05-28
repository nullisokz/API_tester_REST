package main

import (
	"github.com/gin-gonic/gin"
	"fmt"
)

type User struct {
	Name string `json:"name"`
	Age int `json:"age"`
}

func main() {
	gin.SetMode(gin.ReleaseMode)

	r := gin.New()

	r.GET("/ping", func(ctx *gin.Context) {
		ctx.JSON(200, gin.H{
			"message": "pong",
		})
	})

	r.POST("/greet", func(ctx *gin.Context) {
    var user User

    if err := ctx.ShouldBindJSON(&user); err != nil {
        ctx.JSON(400, gin.H{
            "error": err.Error(),
        })
        return
    }

    ctx.JSON(200, gin.H{
        "greeting": "Hej " + user.Name + ", du är " + fmt.Sprint(user.Age) + " år gammal",
    })
})

	r.Run(":8000")
}
