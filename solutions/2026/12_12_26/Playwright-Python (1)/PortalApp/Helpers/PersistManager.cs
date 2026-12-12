using PortalApp.Models;
using System.Collections.Generic;
using System.Text.Json;
using System.Threading.Tasks;
namespace PortalApp.Helperss;


public class PersistManager
{
    public static async Task <List<Register>> LoadAsync(string filepath, CancellationToken cancellationToken)
    {
        List<Register> registers=new List<Register>();
        if(File.Exists(filepath))
        {
            string json=await File.ReadAllTextAsync(filepath,cancellationToken);
            registers=JsonSerializer.Deserialize<List<Register>>(json);
        }
        return registers;
    }

    public static async Task<bool> DumpAsync(string filepath,List<Register> registers,CancellationToken cancellationToken)
    {
       string directory =Path.GetDirectoryName(filepath);
       if(!string.IsNullOrEmpty(directory))
        {
            Directory.CreateDirectory(directory);
        }

        string json=JsonSerializer.Serialize(registers,JsonSerializerOptions.Default);
        await File.WriteAllTextAsync(filepath,json,cancellationToken);
        return true;
    }
}