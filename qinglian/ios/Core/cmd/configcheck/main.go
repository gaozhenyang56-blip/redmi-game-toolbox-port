package main
import("os";"fmt";core "qinglian.local/ioscore")
func main(){for _,name:=range os.Args[1:]{b,e:=os.ReadFile(name);if e!=nil{panic("fixture read failed")};if core.CheckConfig(string(b))!=nil{panic("generated fixture rejected by native core")}};fmt.Println("Native core accepted all generated protocol/routing fixtures")}
