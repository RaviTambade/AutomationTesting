namespace PortalApp.Repositories;

using PortalApp.Models;
using PortalApp.Models;

public interface IRegisterRepository
{
  Task<List<Register>> GetAllRegisterAsync(CancellationToken cancellationToken);
  Task<Register> GetByUserNameAsync(string username, CancellationToken cancellationToken);

  Task<bool> CreateAsync(Register theRegister, CancellationToken cancellationToken);


}